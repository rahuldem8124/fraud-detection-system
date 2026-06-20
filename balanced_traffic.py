import requests
import random
import time
import json

# Configuration
API_URL = "http://localhost:4000/api/transaction"
DELAY = 1.5  # Seconds between transactions

def get_safe_profile():
    """Generates a transaction that looks mathematically NORMAL."""
    return {
        "Time": random.randint(1000, 100000),
        "Amount": round(random.uniform(10, 500), 2),
        # Normal features usually float around 0 with variance of 1
        **{f"V{i}": random.gauss(0, 1.0) for i in range(1, 29)}
    }

def get_fraud_profile():
    """Generates a transaction that triggers the XGBoost Model."""
    # We use 'random.gauss' centered on specific values that imply fraud
    # based on the original Credit Card Dataset analysis.
    base_data = {f"V{i}": random.gauss(0, 1.0) for i in range(1, 29)}
    
    # OVERRIDE key features to force detection
    base_data["V14"] = random.gauss(-10.0, 2.0)  # Strongest fraud signal
    base_data["V12"] = random.gauss(-10.0, 2.0)
    base_data["V17"] = random.gauss(-10.0, 2.0)
    base_data["V4"]  = random.gauss(5.0, 1.0)    # Fraud often has high V4
    base_data["V10"] = random.gauss(-5.0, 1.0)

    return {
        "Time": random.randint(1000, 100000),
        "Amount": round(random.uniform(0, 20), 2), # Fraud is often small test amounts
        **base_data
    }

def start_simulation():
    print(f"⚖️  Starting Balanced Simulation (approx 20% Fraud)...")
    print(f"📡 Target: {API_URL}")
    print("------------------------------------------------------")

    try:
        while True:
            # 1. Decide: Safe or Fraud? (20% chance of Fraud for demo)
            is_fraud_scenario = random.random() < 0.2
            
            if is_fraud_scenario:
                payload = get_fraud_profile()
                log_prefix = "⚠️  SENDING FRAUD..."
            else:
                payload = get_safe_profile()
                log_prefix = "🟢 Sending Safe..."

            # 2. Send to Node.js Backend
            try:
                start_time = time.time()
                response = requests.post(API_URL, json=payload)
                latency = (time.time() - start_time) * 1000
                
                if response.status_code == 200:
                    try:
                        # Attempt to parse JSON. If it fails, it means the React toggle is OFF.
                        data = response.json()
                        is_detected = data['prediction']['isFraud']
                        prob = data['prediction']['probability']
                        
                        # Formatting the output
                        status_icon = "🔴 DETECTED" if is_detected else "🟢 CLEAN"
                        
                        # Check if we expected fraud but it wasn't caught (Model Miss)
                        if is_fraud_scenario and not is_detected:
                            status_icon = "❌ MISSED (False Negative)"
                        # Check if we sent safe but it was flagged (False Positive)
                        elif not is_fraud_scenario and is_detected:
                            status_icon = "⁉️  FALSE ALARM"

                        print(f"{status_icon} | Risk: {prob*100:5.1f}% | Latency: {latency:.0f}ms")
                    
                    except requests.exceptions.JSONDecodeError:
                        # Catches the plain text message from Node.js when traffic is dropped
                        print(f"⏸️  Simulation Paused: {response.text.strip()} (Toggle ONLINE in Dashboard)")
                else:
                    print(f"❌ Server Error: {response.status_code}")
                    
            except requests.exceptions.ConnectionError:
                print("❌ Connection Error: Make sure Node.js (Port 4000) is running!")
                time.sleep(5)

            # 3. Wait before next
            time.sleep(DELAY)

    except KeyboardInterrupt:
        print("\n🛑 Simulation stopped.")

if __name__ == "__main__":
    start_simulation()