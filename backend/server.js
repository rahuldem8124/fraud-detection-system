const express = require('express');
const cors = require('cors');
const axios = require('axios');

const app = express();
const PORT = 4000;
const PYTHON_API_URL = 'http://127.0.0.1:5000/predict'; 

// Middleware
app.use(cors());
app.use(express.json());

// --- IN-MEMORY STORAGE ---
// Instead of a database, we use this array to store data while the server is running.
let transactions = []; 

// --- ROUTES ---

// 1. Process a New Transaction
app.post('/api/transaction', async (req, res) => {
  try {
    const { Amount, Time, ...vFeatures } = req.body;

    // A. Send data to Python ML Model
    const pythonResponse = await axios.post(PYTHON_API_URL, req.body);
    const { is_fraud, fraud_probability, message } = pythonResponse.data;

    // B. Create the Transaction Object
    const newTransaction = {
      id: Date.now().toString(), // Simple unique ID
      amount: Amount,
      time: Time,
      features: vFeatures,
      isFraud: is_fraud === 1,
      fraudProbability: fraud_probability,
      timestamp: new Date()
    };

    // C. Save to our local array (instead of MongoDB)
    transactions.unshift(newTransaction); // Add to the TOP of the list

    // Keep only the last 100 transactions to save memory
    if (transactions.length > 100) {
        transactions = transactions.slice(0, 100);
    }

    // D. Respond to Frontend
    res.json({
      success: true,
      prediction: { isFraud: is_fraud === 1, probability: fraud_probability },
      message: message,
      transactionId: newTransaction.id
    });

  } catch (error) {
    console.error("Error processing transaction:", error.message);
    res.status(500).json({ error: 'Failed to process transaction' });
  }
});

// 2. Get All Transactions
app.get('/api/transactions', (req, res) => {
  // Simply return the array
  res.json(transactions);
});

// 3. Get Alerts (Only Fraud)
app.get('/api/alerts', (req, res) => {
  // Filter the array for fraud cases
  const alerts = transactions.filter(t => t.isFraud === true);
  res.json(alerts);
});

// Start Server
app.listen(PORT, () => {
  console.log(`🚀 Node.js Server running on http://localhost:${PORT}`);
  console.log(`📝 Using In-Memory Storage (No MongoDB)`);
});