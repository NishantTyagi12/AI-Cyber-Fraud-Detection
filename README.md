# 🛡️ AI Cyber Fraud Detection System

An AI-powered Cyber Fraud Detection System built using
**Python, Flask, and Machine Learning** to analyze financial
transactions and identify potentially fraudulent activities.

---

## 🚀 Project Overview

The AI Cyber Fraud Detection System analyzes transaction-related
features and uses a Machine Learning model to classify a transaction
as:

- ✅ Legitimate Transaction
- 🚨 Fraudulent Transaction

The system also generates a **Risk Score** and maintains
**Transaction History** for previously analyzed transactions.

---
linked: https://www.linkedin.com/in/nishant-tyagi-4b3aa1397
## ✨ Features

- 🔐 Secure Login System
- 🤖 AI/ML Based Fraud Detection
- 💳 Transaction Analysis
- 📊 11 Transaction Features
- 📈 Fraud Risk Score
- 📜 Transaction History
- 🗑️ Clear Transaction History
- ℹ️ About Project Page
- ⚡ Real-Time Prediction
- 🌐 Flask Web Application

---

## 🧠 Machine Learning Features

The model analyzes the following 11 features:

1. Transaction Amount
2. Old Balance
3. New Balance
4. Device Change
5. Location Change
6. Transaction Hour
7. Transaction Frequency
8. Average Transaction Amount
9. Account Age
10. Failed Attempts
11. Previous Fraud Count

---

## 🛠️ Technologies Used

### Programming Language

- Python

### Web Framework

- Flask

### Machine Learning

- Scikit-learn
- Random Forest Classifier
- NumPy
- Pandas

### Frontend

- HTML
- CSS
- Jinja2

### Development Environment

- IntelliJ IDEA
- Git
- GitHub

---

## 📂 Project Structure

```text
AI-Cyber-Fraud-Detection/
│
├── app.py
│
├── dataset/
│   ├── fraud_data.csv
│   └── generate_dataset.py
│
├── ml/
│   ├── train_model.py
│   ├── predict.py
│   └── test_db.py
│
├── model/
│   └── fraud_model.pkl
│
├── templates/
│   ├── login.html
│   ├── dashboard.html
│   ├── fraud_detection.html
│   ├── transaction_history.html
│   ├── about.html
│   ├── index.html
│   └── result.html
│
├── requirement.txt
│
└── README.md
