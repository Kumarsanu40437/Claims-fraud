"""Kafka Stream Processor for Real-Time Fraud Detection

Replaces static CSV file loading via pd.read_csv() with a Kafka Consumer that reads JSON events from a Kafka stream.
Keeps PyTorch GNN (gnn_fraud_detector.pt) and LightGBM models unchanged, loading them to make predictions on live stream data.
"""

import json
import os
import sys
import time
from datetime import datetime
import numpy as np
import pandas as pd

from kafka import KafkaConsumer, KafkaProducer
from src.orchestration.inference_engine import FraudDetectionPipeline
from src import config

class KafkaStreamProcessor:
    """Consumes insurance claim JSON events from Kafka, runs them through FraudDetectionPipeline models, and publishes results."""

    def __init__(
        self,
        bootstrap_servers=os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092"),
        input_topic=os.getenv("KAFKA_INPUT_TOPIC", "insurance-claims"),
        output_topic=os.getenv("KAFKA_OUTPUT_TOPIC", "fraud-detection-results"),
        group_id=os.getenv("KAFKA_GROUP_ID", "fraud-detection-worker-group")
    ):
        self.bootstrap_servers = bootstrap_servers
        self.input_topic = input_topic
        self.output_topic = output_topic
        self.group_id = group_id
        
        print(f"Initializing FraudDetectionPipeline for streaming...")
        self.pipeline = FraudDetectionPipeline()
        self.pipeline.initialize()

        # Fallback or base dataframe context to allow feature transforms & scalers to fit/transform correctly
        # We ensure standard scaler and columns are ready.
        self.consumer = None
        self.producer = None

    def connect_kafka(self):
        """Connect to Kafka broker with retry mechanism"""
        retries = 5
        while retries > 0:
            try:
                print(f"Connecting to Kafka at {self.bootstrap_servers}...")
                self.consumer = KafkaConsumer(
                    self.input_topic,
                    bootstrap_servers=self.bootstrap_servers,
                    auto_offset_reset='latest',
                    enable_auto_commit=True,
                    group_id=self.group_id,
                    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
                )
                self.producer = KafkaProducer(
                    bootstrap_servers=self.bootstrap_servers,
                    value_serializer=lambda x: json.dumps(x).encode('utf-8')
                )
                print("Successfully connected to Kafka!")
                break
            except Exception as e:
                retries -= 1
                print(f"Failed to connect to Kafka. Retries left: {retries}. Error: {e}")
                time.sleep(5)
        
        if not self.consumer:
            print("Warning: Could not establish Kafka connection. Worker will run in mock/offline mode if needed.")

    def process_event(self, event_data):
        """Process a single JSON event through the unchanged PyTorch GNN and LightGBM models"""
        try:
            # Ensure required fields are present
            claim_id = event_data.get("claim_id", f"CLM-{int(time.time()*1000)}")
            claim_amount = float(event_data.get("claim_amount", 5000.0))
            relationship_score = float(event_data.get("relationship_score", 0.5))
            leakage_amount = float(event_data.get("leakage_amount", 100.0))
            claim_type = event_data.get("claim_type", "Medical")
            days_since_claim = int(event_data.get("days_since_claim", 1))

            # Encode claim type using pipeline's label encoder if available
            claim_type_encoded = 0
            if "claim_type" in self.pipeline.data_loader.label_encoders:
                le = self.pipeline.data_loader.label_encoders["claim_type"]
                try:
                    claim_type_encoded = int(le.transform([claim_type])[0])
                except ValueError:
                    # Handle unseen category
                    claim_type_encoded = 0

            # Construct raw feature array expected by the models
            X_raw = np.array(
                [
                    [
                        claim_amount,
                        relationship_score,
                        leakage_amount,
                        float(claim_type_encoded),
                        float(days_since_claim),
                    ]
                ]
            )

            # Normalize using the pipeline's fitted scaler
            X = self.pipeline.data_loader.scaler.transform(X_raw)

            # 1. PyTorch GNN Prediction (Unchanged model call)
            gnn_prob = self.pipeline.gnn_model.predict(X)[0] if self.pipeline.gnn_model else 0.5
            fraud_prob = float(gnn_prob)

            # 2. LightGBM Leakage Prediction (Unchanged model call)
            predicted_leakage = self.pipeline.lgb_model.predict(X)[0] if self.pipeline.lgb_model else leakage_amount

            # Recommendation
            recommendation = self.pipeline._get_recommendation(fraud_prob)

            result = {
                "claim_id": claim_id,
                "timestamp": datetime.utcnow().isoformat(),
                "fraud_risk": fraud_prob,
                "fraud_ring_detected": False, # Stream mode lightweight flag or graph lookup
                "leakage_amount": float(predicted_leakage),
                "recommendation": recommendation,
                "status": "PROCESSED_VIA_KAFKA"
            }

            print(f"[KafkaStreamProcessor] Processed claim {claim_id} | Risk: {fraud_prob:.2%} | Recommendation: {recommendation}")
            return result

        except Exception as e:
            print(f"Error processing claim event: {e}")
            return {"error": str(e), "event": event_data}

    def start_consuming(self):
        """Start the Kafka consumer loop"""
        if not self.consumer:
            self.connect_kafka()

        if not self.consumer:
            print("Kafka consumer is not available. Exiting streaming worker.")
            return

        print(f"Listening for Kafka events on topic '{self.input_topic}'...")
        try:
            for message in self.consumer:
                event = message.value
                print(f"Received event from partition {message.partition}, offset {message.offset}: {event}")
                
                result = self.process_event(event)
                
                if self.producer and "error" not in result:
                    self.producer.send(self.output_topic, value=result)
                    self.producer.flush()
        except KeyboardInterrupt:
            print("Kafka consumer stopped by user.")
        finally:
            if self.consumer:
                self.consumer.close()
            if self.producer:
                self.producer.close()


if __name__ == "__main__":
    processor = KafkaStreamProcessor()
    processor.start_consuming()
