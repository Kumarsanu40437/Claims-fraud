"""Apache Flink PyFlink Streaming Fraud Detection Job

Reads real-time insurance claim JSON events from Kafka, loads the unchanged PyTorch GNN and LightGBM models,
and executes real-time prediction using PyFlink (DataStream API).
"""

import os
import json
import numpy as np
from pyflink.datastream import StreamExecutionEnvironment
from pyflink.common.serialization import SimpleStringSchema
from pyflink.common.typeinfo import Types
from pyflink.datastream.connectors.kafka import FlinkKafkaConsumer, FlinkKafkaProducer
from pyflink.common import Properties

from src.orchestration.inference_engine import FraudDetectionPipeline
from src import config

class FlinkFraudDetectionWorker:
    """PyFlink streaming job for real-time insurance fraud detection from Kafka"""

    def __init__(self):
        print("Initializing Flink Pipeline & Fraud Detection Models...")
        # Initialize pipeline to load fitted scaler and models
        self.pipeline = FraudDetectionPipeline()
        self.pipeline.initialize()

    def process_record(self, value_str):
        """Process a single JSON string record from Kafka and return prediction result as JSON string"""
        try:
            event = json.loads(value_str)
            claim_id = event.get("claim_id", "CLM-UNKNOWN")
            claim_amount = float(event.get("claim_amount", 5000.0))
            relationship_score = float(event.get("relationship_score", 0.5))
            leakage_amount = float(event.get("leakage_amount", 100.0))
            claim_type = event.get("claim_type", "Medical")
            days_since_claim = int(event.get("days_since_claim", 1))

            # Encode claim type
            claim_type_encoded = 0
            if "claim_type" in self.pipeline.data_loader.label_encoders:
                le = self.pipeline.data_loader.label_encoders["claim_type"]
                try:
                    claim_type_encoded = int(le.transform([claim_type])[0])
                except ValueError:
                    claim_type_encoded = 0

            # Construct feature array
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

            # Normalize using fitted scaler
            X = self.pipeline.data_loader.scaler.transform(X_raw)

            # Unchanged PyTorch GNN Model prediction
            gnn_prob = self.pipeline.gnn_model.predict(X)[0] if self.pipeline.gnn_model else 0.5
            fraud_prob = float(gnn_prob)

            # Unchanged LightGBM Model prediction
            predicted_leakage = self.pipeline.lgb_model.predict(X)[0] if self.pipeline.lgb_model else leakage_amount

            recommendation = self.pipeline._get_recommendation(fraud_prob)

            result = {
                "claim_id": claim_id,
                "fraud_risk": fraud_prob,
                "leakage_amount": float(predicted_leakage),
                "recommendation": recommendation,
                "processor": "Apache PyFlink + Kafka"
            }
            return json.dumps(result)
        except Exception as e:
            return json.dumps({"error": str(e), "raw": value_str})

    def run(self):
        """Configure and start PyFlink Stream Execution Environment"""
        env = StreamExecutionEnvironment.get_execution_environment()
        env.set_parallelism(1)

        # Kafka Consumer Properties
        kafka_props = Properties()
        kafka_props.setProperty("bootstrap.servers", os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092"))
        kafka_props.setProperty("group.id", "flink-fraud-consumer-group")

        # Create Kafka Source
        kafka_consumer = FlinkKafkaConsumer(
            topics="insurance-claims",
            deserialization_schema=SimpleStringSchema(),
            properties=kafka_props
        )

        stream = env.add_source(kafka_consumer)

        # Apply transformation function (predicting fraud using unchanged PyTorch/LightGBM models)
        processed_stream = stream.map(lambda x: self.process_record(x), output_type=Types.STRING())

        # Create Kafka Sink
        kafka_producer = FlinkKafkaProducer(
            topic="fraud-detection-results",
            serialization_schema=SimpleStringSchema(),
            producer_config=kafka_props
        )

        processed_stream.add_sink(kafka_producer)

        print("Starting Apache Flink Stream Execution Job...")
        env.execute("Insurance Fraud Detection Flink Streaming Job")

if __name__ == "__main__":
    worker = FlinkFraudDetectionWorker()
    worker.run()
