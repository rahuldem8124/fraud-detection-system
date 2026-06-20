const express = require('express');
const cors = require('cors');
const axios = require('axios');

const app = express();
const PORT = 4000;
const PYTHON_API_URL = 'http://127.0.0.1:5000/predict'; 

app.use(cors());
app.use(express.json());

let transactions = []; 
let isSimulationActive = false;

app.get('/api/settings/simulation', (req, res) => {
  res.json({ isLive: isSimulationActive });
});

app.post('/api/settings/simulation', (req, res) => {
  isSimulationActive = req.body.isLive;
  console.log(`Simulation traffic is now ${isSimulationActive ? 'ACCEPTED' : 'DROPPED'}`);
  res.json({ success: true, isLive: isSimulationActive });
});

app.post('/api/transaction', async (req, res) => {
  if (!isSimulationActive) {
    return res.status(200).send("Traffic dropped - simulation offline.");
  }

  try {
    const { Amount, Time, ...vFeatures } = req.body;

    const pythonResponse = await axios.post(PYTHON_API_URL, req.body);
    const { is_fraud, fraud_probability, message } = pythonResponse.data;

    const newTransaction = {
      id: Date.now().toString(),
      amount: Amount,
      time: Time,
      features: vFeatures,
      isFraud: is_fraud === 1,
      fraudProbability: fraud_probability,
      timestamp: new Date()
    };

    transactions.unshift(newTransaction);

    if (transactions.length > 100) {
        transactions = transactions.slice(0, 100);
    }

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

app.get('/api/transactions', (req, res) => {
  res.json(transactions);
});

app.get('/api/alerts', (req, res) => {
  const alerts = transactions.filter(t => t.isFraud === true);
  res.json(alerts);
});

app.listen(PORT, () => {
  console.log(`Node.js Server running on http://localhost:${PORT}`);
  console.log(`Using In-Memory Storage`);
});