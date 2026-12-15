
# 🛍️ Customer Intention Prediction

An end-to-end Machine Learning project that predicts whether an online shopping visitor is likely to make a purchase based on browsing behavior and session information.

## 🌐 Live Demo

[Customer Intention Prediction](https://customer-intention-prediction.streamlit.app/)

## ✨ Features

- Analyze customer browsing behavior and purchase patterns.
- Perform Exploratory Data Analysis (EDA).
- Preprocess numerical and categorical features.
- Train and compare four classification models.
- Apply 5-Fold Stratified Cross-Validation.
- Implement Weighted Voting and Stacking ensemble methods.
- Evaluate models using Accuracy, Precision, Recall, F1-Score, ROC-AUC, and PR-AUC.
- Track experiments and model performance using MLflow.
- Deploy the best-performing model through an interactive Streamlit application.
- Predict customer purchase probability.

## 🛠️ Built With

- Python
- Pandas & NumPy
- Matplotlib & Seaborn
- Scikit-learn
- MLflow
- Streamlit
- Joblib

## 📁 Project Structure

```text
Customer-Purchase-Prediction/
│
├── app.py
├── data/
│   └── online_shoppers_intention.csv
├── mlflow.db
├── models/
│   └── best_model.joblib
├── notebooks
│   ├── mlruns/
│   └── online_shoppers_intention.ipynb
├── static/
│   └── style.css
├── README.md
└── requirements.txt
```

## 🤖 Machine Learning Models

Four classification algorithms were trained and compared:

- Logistic Regression
- Random Forest
- K-Nearest Neighbors (KNN)
- Support Vector Machine (SVM)

Two ensemble learning techniques were also implemented:

- Weighted Voting
- Stacking

## 📊 Model Evaluation

Models were evaluated using multiple classification metrics, with particular attention to Recall, F1-Score, and PR-AUC due to the imbalanced nature of the dataset.

**Stacking** was selected as the final model, achieving:

| Metric | Score |
|---|---:|
| Accuracy | 86.86% |
| Precision | 55.39% |
| Recall | 78.01% |
| F1-Score | 64.78% |
| ROC-AUC | 92.14% |
| PR-AUC | 72.08% |

## 🧪 MLflow Experiment Tracking

MLflow is used to track experiments, log model parameters and evaluation metrics, and compare the performance of all six models.

## 🌐 Streamlit Web Application

An interactive web application that allows users to enter customer session information and receive:

- Predicted purchase outcome.
- Estimated purchase probability.

The application uses the exported Stacking model for predictions.

## 🚀 Getting Started

**1. Clone the repository**

```bash
git clone https://github.com/rosaraad/customer-purchase-prediction.git
cd customer-purchase-prediction
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Run the application**

```bash
streamlit run app.py
```

## 👩‍💻 Author

**Rosa Raad**

[GitHub](https://github.com/rosaraad)
