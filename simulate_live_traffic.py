import requests
import random
import time
import json

# Configuration
API_URL = "http://localhost:4000/api/transaction"
DELAY = 2  # Seconds between transactions (make it faster/slower here)

def generate_transaction():
    # 90% chance of being a Normal Transaction
    if random.random() < 0.9:
        return {
            "Time": random.randint(0, 100000),
            "Amount": round(random.uniform(10, 500), 2), # Normal amounts
            # Normal PCA features usually hover around 0
            **{f"V{i}": random.uniform(-2, 2) for i in range(1, 29)}
        }
    
    # 10% chance of being FRAUD (Anomalous patterns)
    else:
        print("⚠️  Generating FRAUD pattern...")
        return {
            "Time": random.randint(0, 100000),
            "Amount": round(random.uniform(0, 20), 2), # Fraud often small amounts or very specific
            # Fraudulent PCA features often have extreme outliers (based on dataset analysis)
            **{f"V{i}": random.uniform(-2, 2) for i in range(1, 29)},
            "V14": random.uniform(-15, -5), # Strong indicator in this dataset
            "V12": random.uniform(-15, -5),
            "V17": random.uniform(-15, -5),
        }

def start_simulation():
    print(f"🚀 Starting Live Traffic Simulation to {API_URL}...")
    print("Press Ctrl+C to stop.\n")

    transaction_count = 0
    try:
        while True:
            # 1. Generate Data
            payload = generate_transaction()
            
            # 2. Send to Node.js Backend
            try:
                response = requests.post(API_URL, json=payload)
                if response.status_code == 200:
                    data = response.json()
                    status = "🔴 FRAUD DETECTED" if data['prediction']['isFraud'] else "🟢 Safe"
                    print(f"[{transaction_count}] Sent ${payload['Amount']} -> {status} (Prob: {data['prediction']['probability']:.4f})")
                else:
                    print(f"❌ Error: {response.status_code}")
            except Exception as e:
                print(f"❌ Connection Error: Is Node.js running? {e}")

            # 3. Wait
            transaction_count += 1
            time.sleep(DELAY)

    except KeyboardInterrupt:
        print("\n🛑 Simulation stopped.")

if __name__ == "__main__":
    start_simulation()