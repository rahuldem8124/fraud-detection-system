import requests
import random
import json

API_URL = "http://localhost:4000/api/transaction"

def send_extreme_fraud():
    print("🧨 Sending EXTREME Fraud Transaction...")

    # These values are massive outliers based on the dataset analysis
    payload = {
        "Time": 99999, 
        "Amount": 0.00,  # Fraudsters often test cards with 0 or low amounts
        "V1": -5.0, "V2": 5.0, "V3": -10.0, "V4": 10.0, 
        "V5": -5.0, "V6": -2.0, "V7": -10.0, "V8": 5.0,
        "V9": -5.0, "V10": -15.0, "V11": 10.0, 
        "V12": -20.0, # <--- The AI hates negative values here
        "V13": 1.0, 
        "V14": -20.0, # <--- This is the biggest red flag for this dataset
        "V15": 0.0, "V16": -10.0, 
        "V17": -25.0, # <--- Another massive red flag
        "V18": -5.0, "V19": 2.0, "V20": 1.0, 
        "V21": 2.0, "V22": 0.0, "V23": 0.0, "V24": 0.0, 
        "V25": 0.0, "V26": 0.0, "V27": 2.0, "V28": 0.0
    }

    try:
        response = requests.post(API_URL, json=payload)
        data = response.json()
        
        if data['prediction']['isFraud']:
            print("\n✅ SUCCESS! The model CAUGHT it.")
            print(f"🔥 Fraud Probability: {data['prediction']['probability']:.5f}")
            print("Check your dashboard now!")
        else:
            print("\n❌ The model STILL thinks it's safe.")
            print(f"Probability: {data['prediction']['probability']}")
            
    except Exception as e:
        print(f"❌ Connection Error: {e}")

if __name__ == "__main__":
    send_extreme_fraud()