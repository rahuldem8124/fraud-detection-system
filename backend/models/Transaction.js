const mongoose = require('mongoose');

const TransactionSchema = new mongoose.Schema({
  // Input Features
  amount: { type: Number, required: true },
  time: { type: Number, required: true },
  // We will store the V1-V28 features as an object to keep it clean
  features: { type: Object, required: true },
  
  // Prediction Results (from Python)
  isFraud: { type: Boolean, required: true },
  fraudProbability: { type: Number, required: true },
  
  // Metadata
  timestamp: { type: Date, default: Date.now }
});

module.exports = mongoose.model('Transaction', TransactionSchema);
