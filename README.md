# 🛡️ SecuScan AI

<div align="center">

### **Explainable AI-Powered Real-Time Fraud Detection Platform**

An end-to-end AI-powered fraud detection platform that combines **Machine Learning**, **Explainable AI (SHAP)**, **FastAPI**, and **React** to identify suspicious financial transactions in real time while providing transparent and interpretable predictions.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi)
![React](https://img.shields.io/badge/React-Frontend-61DAFB?style=for-the-badge&logo=react)
![XGBoost](https://img.shields.io/badge/XGBoost-ML-orange?style=for-the-badge)
![SHAP](https://img.shields.io/badge/Explainable%20AI-SHAP-red?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

</div>

---

# 📖 Overview

Financial fraud is becoming increasingly sophisticated, making traditional rule-based detection systems ineffective against evolving attack patterns.

**SecuScan AI** is a production-oriented fraud detection platform that leverages **Machine Learning**, **Explainable AI**, and **real-time transaction analytics** to detect fraudulent activities with high accuracy while ensuring complete transparency in model predictions.

The platform combines:

- 🧠 XGBoost-based Fraud Detection
- ⚡ FastAPI REST Backend
- 🌐 React Frontend Dashboard
- 📊 SHAP Explainability
- 📈 Live Transaction Monitoring
- 🔄 Fraud Traffic Simulation

Unlike traditional black-box ML systems, SecuScan AI provides clear explanations for every prediction, enabling analysts to understand **why** a transaction has been classified as fraudulent.

---

# ✨ Features

## 🤖 Machine Learning

- XGBoost-based fraud detection
- Ensemble learning
- Feature engineering
- High-performance classification
- Probability-based fraud scoring

---

## 🧠 Explainable AI

- SHAP Explainability
- Global Feature Importance
- Local Prediction Explanations
- Model Transparency
- Interpretable AI Decisions

---

## 🚀 Backend

- FastAPI REST APIs
- Modular Backend Architecture
- API-based Prediction Service
- JSON Response Support

---

## 🌐 Frontend

- React Dashboard
- Live Transaction Monitoring
- Fraud Analytics
- Interactive User Interface
- Real-Time Prediction Display

---

## 📊 Analytics

- Fraud Probability
- Transaction Risk Score
- Live Prediction Results
- Fraud Detection Alerts
- Explainability Reports

---

## 🔄 Simulation

- Live Transaction Generator
- Fraud Injection
- Balanced Traffic Simulation

---

# 🏗 System Architecture

```
                    ┌─────────────────────┐
                    │   React Frontend    │
                    └──────────┬──────────┘
                               │
                          REST APIs
                               │
                    ┌──────────▼──────────┐
                    │  FastAPI Backend    │
                    └──────────┬──────────┘
                               │
               ┌───────────────┴───────────────┐
               │                               │
               ▼                               ▼
     Machine Learning Engine         Traffic Simulation
               │
               ▼
       XGBoost Prediction
               │
               ▼
      SHAP Explainability
               │
               ▼
      Fraud Prediction Result
```

---

# 📂 Project Structure

```
SecuScanAI/
│
├── backend/                     # FastAPI Backend
│
├── ml-backend/                  # Machine Learning Engine
│
├── web-frontend/                # React Frontend
│
├── balanced_traffic.py          # Balanced transaction simulator
├── simulate_live_traffic.py     # Live traffic generator
├── force_fraud.py               # Fraud injection simulator
│
├── package.json
├── package-lock.json
├── .gitignore
└── README.md
```

---

# 🧠 Machine Learning Workflow

```
Raw Financial Transactions
             │
             ▼
 Data Cleaning
             │
             ▼
 Feature Engineering
             │
             ▼
 XGBoost Classifier
             │
             ▼
 Fraud Probability
             │
             ▼
 SHAP Explainability
             │
             ▼
 Prediction Dashboard
```

---

# ⚙️ Technology Stack

## Programming Language

- Python
- JavaScript

---

## Machine Learning

- XGBoost
- Scikit-learn
- Pandas
- NumPy

---

## Explainable AI

- SHAP

---

## Backend

- FastAPI
- Uvicorn
- REST APIs

---

## Frontend

- React
- HTML
- CSS
- JavaScript

---

## Development Tools

- Git
- GitHub
- VS Code

---

# 🚀 Getting Started

## Clone Repository

```bash
git clone https://github.com/rahuldem8124/SecuScanAI.git

cd SecuScanAI
```

---

# Backend

```bash
cd backend

pip install -r requirements.txt

uvicorn main:app --reload
```

---

# ML Backend

```bash
cd ml-backend

pip install -r requirements.txt

python predict.py
```

---

# Frontend

```bash
cd web-frontend

npm install

npm start
```

---

# ▶ Running Simulations

### Live Transaction Stream

```bash
python simulate_live_traffic.py
```

### Balanced Transaction Dataset

```bash
python balanced_traffic.py
```

### Force Fraud Cases

```bash
python force_fraud.py
```

---

# 📈 Dashboard Features

The platform provides:

- 📊 Live Transactions
- 🚨 Fraud Alerts
- 📉 Fraud Probability
- 📌 Prediction Confidence
- 🧠 SHAP Explainability
- 📋 Transaction Analytics

---

# 📚 Research Publication

The research behind **SecuScan AI** has been published in a peer-reviewed journal.

## **SecuScan AI: Explainable Machine Learning Framework for Fraud Detection**

**Journal of Advanced Research in Artificial Intelligence & It's Applications (JARAIIA)**

**e-ISSN:** **3048-6440**

🔗 **Publication Link**

http://hbrppublication.com/OJS/index.php/JARAIIA/article/view/10067

The publication presents the complete machine learning pipeline, explainable AI methodology, fraud detection framework, and experimental evaluation of SecuScan AI.

---

# 📷 Screenshots

Create an **assets/** folder and add:

```
assets/
│
├── dashboard.png
├── live_transactions.png
├── fraud_alert.png
├── shap_summary.png
├── confusion_matrix.png
├── roc_curve.png
└── architecture.png
```

Then display them here:

```markdown
## Dashboard

![Dashboard](assets/dashboard.png)

## SHAP Explainability

![SHAP](assets/shap_summary.png)

## Fraud Alerts

![Alerts](assets/fraud_alert.png)
```

---

# 🔮 Future Improvements

- Docker Deployment
- PostgreSQL Integration
- Redis Caching
- Kafka Streaming
- Kubernetes Support
- AWS Deployment
- CI/CD Pipeline
- Graph Neural Networks
- Deep Learning Models
- Multi-Agent AI Fraud Investigation
- LLM-powered Fraud Analysis Assistant

---

# 👨‍💻 Author

## Rahul A N

**AI / ML Engineer**

📧 Email: **rahuan2004@gmail.com**

🔗 GitHub: **https://github.com/rahuldem8124**

---

# ⭐ Support

If you found this project useful, please consider giving it a **⭐ Star** on GitHub.

It helps support the project and encourages further development.

---

## 📜 License

This project is licensed under the **MIT License**.


# 📦 Research Archive (Zenodo)

The complete **SecuScan AI** project has been archived on **Zenodo**, ensuring long-term preservation, versioning, and reproducible access for research and academic use.

### Zenodo Record

🔗 https://zenodo.org/records/20755591

Zenodo provides:

- 📦 Permanent archival of the project
- 📄 Citable research record
- 🔖 DOI-based referencing
- 🔄 Version tracking
- 🌍 Open-access availability
