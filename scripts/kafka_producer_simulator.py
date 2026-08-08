"""Kafka Producer Simulator for Hackathon Testing

Publishes sample insurance claim JSON events to a Kafka topic (`insurance-claims`),
allowing you to test the Kafka Stream Processor in real-time.
"""

import json
import time
import random
from kafka import KafkaProducer
from src import config

def generate_sample_claim(index):
    """Generate a realistic sample insurance claim event"""
    claim_types = ["Medical", "Vehicle", "Property", "Life"]
    return {
        "claim_id": f"CLM-STREAM-{index}-{random.randint(1000, 9999)}",
        "claimant_id": f"CUST-{random.randint(100, 500)}",
        "claimant_name": f"Test User {index}",
        "claim_amount": round(random.uniform(1000.0, 25000.0), 2),
        "relationship_score": round(random.uniform(0.1, 0.99), 2),
        "leakage_amount": round(random.uniform(0.0, 5000.0), 2),
        "claim_type": random.choice(claim_types),
        "days_since_claim": random.randint(1, 30),
        "timestamp": time.time()
    }

def run_producer(bootstrap_servers="localhost:9092", topic="insurance-claims", num_events=20, delay=2.0):
    """Produce sample claims to Kafka topic"""
    print(f"Connecting Kafka Producer to {bootstrap_servers}...")
    try:
        producer = KafkaProducer(
            bootstrap_servers=bootstrap_servers,
            value_serializer=lambda x: json.dumps(x).encode('utf-8')
        )
        print(f"Connected! Publishing {num_events} events to topic '{topic}' with {delay}s delay...")
        
        for i in range(1, num_events + 1):
            event = generate_sample_claim(i)
            producer.send(topic, value=event)
            producer.flush()
            print(f"[{i}/{num_events}] Published claim event: {event['claim_id']} ($ {event['claim_amount']})")
            time.sleep(delay)
            
        print("Finished publishing sample streaming events.")
        producer.close()
    except Exception as e:
        print(f"Error producing to Kafka (Is Kafka running?): {e}")
        print("\nTip: If you don't have a local Kafka cluster running, you can start one via docker-compose:")
        print("  docker-compose up -d")

if __name__ == "__main__":
    run_producer()
