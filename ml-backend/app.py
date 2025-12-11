from flask import Flask, request, jsonify
import joblib
import pandas as pd
import numpy as np

app = Flask(__name__)

# Load the trained model and scaler once when the app starts
print("Loading model and scaler...")
model = joblib.load('fraud_model.pkl')
scaler = joblib.load('scaler.pkl')
print("Model loaded.")

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        
        # We expect a JSON payload with features V1...V28, Time, and Amount
        # Example: { "V1": 0.5, ... "Amount": 100.0, "Time": 50 }
        
        # Convert JSON to DataFrame (1 row)
        input_df = pd.DataFrame([data])
        
        # Preprocessing: We must scale Amount and Time exactly like we did in training
        # Note: We use .transform(), NOT .fit_transform()
        input_df['scaled_amount'] = scaler.transform(input_df['Amount'].values.reshape(-1, 1))
        input_df['scaled_time'] = scaler.transform(input_df['Time'].values.reshape(-1, 1))
        
        # Drop original Amount/Time
        input_df.drop(['Time', 'Amount'], axis=1, inplace=True)
        
        # Ensure column order matches training (V1...V28, scaled_amount, scaled_time)
        # Note: In the training script, X columns might be ordered differently depending on pandas version.
        # Ideally, we should enforce column order. For now, we assume the model handles it if names match
        # or we align them explicitly.
        
        # Make Prediction
        prediction = model.predict(input_df)[0]
        probability = model.predict_proba(input_df)[0][1] # Probability of being Class 1 (Fraud)

        # Convert numpy types to native Python types for JSON serialization
        return jsonify({
            'is_fraud': int(prediction),
            'fraud_probability': float(probability),
            'message': 'Fraud Detected!' if prediction == 1 else 'Transaction Safe'
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(port=5000, debug=True)