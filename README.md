# FinTech Customer Churn Prediction

## 1. Project Overview
Customer churn is a major challenge in the FinTech industry. This project uses Machine Learning techniques to predict customer churn and identify customers who are at risk of leaving the platform.

The project provides a customer risk analysis dashboard using Streamlit and stores prediction results in a MySQL database.

## 2. Project Objectives
- Analyze customer behavior and churn patterns.
- Perform data cleaning and Exploratory Data Analysis (EDA).
- Build a Machine Learning classification model.
- Predict customer churn probability.
- Categorize customers into Low, Medium, and High Risk.
- Visualize model performance and customer risk.
- Integrate MySQL with a Streamlit dashboard.

## 3. Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Logistic Regression
- MySQL
- Streamlit
- Plotly
- GitHub

## 4. Machine Learning Workflow
1. Data Collection
2. Data Cleaning
3. Missing Value Handling
4. Exploratory Data Analysis (EDA)
5. Feature Encoding
6. Train-Test Split
7. Feature Scaling
8. Logistic Regression Model Training
9. Model Evaluation
10. Threshold Optimization
11. Customer Risk Categorization

## 5. Model Evaluation

The Logistic Regression model was evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix
- ROC-AUC

### Optimized Model Test Results

| Metric | Score |
|---|---:|
| Accuracy | 90.00% |
| Precision | 19.51% |
| Recall | 32.00% |
| F1 Score | 24.24% |

The model uses an optimized classification threshold selected based on validation F1 score.

## 6. Customer Risk Categorization

Customers are categorized based on predicted churn probability:

- High Risk: Probability >= 0.70
- Medium Risk: Probability >= 0.30 and < 0.70
- Low Risk: Probability < 0.30

These thresholds are project-defined risk bands.

## 7. MySQL Database Integration

Database Name: fintech_churn_db

Table Name: customer_risk_report

The prediction report is stored in MySQL for querying and analysis.

## 8. Streamlit Dashboard Features

- Total Customer Count
- High Risk Customer Count
- Medium Risk Customer Count
- Low Risk Customer Count
- Customer Risk Distribution Chart
- Churn Probability Distribution
- Confusion Matrix Visualization
- Model Performance Metrics
- Risk Category Filter
- CSV Report Download

## 9. Project Structure

```text
fintech-customer-churn-prediction/
│
├── app.py
├── optimized_churn_model.pkl
├── optimized_churn_scaler.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## 10. How to Run the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

Configure database credentials locally if using MySQL integration.

## 11. Deployment

The Streamlit dashboard is deployed using Streamlit Community Cloud.

GitHub Repository:
[Add your GitHub repository link here]

Live Streamlit Application:
[Add your deployed Streamlit URL here]

## 12. Conclusion

This project demonstrates how Machine Learning can be used to identify customers at risk of churn in the FinTech sector.

The dashboard provides customer risk insights, model evaluation results, and downloadable prediction reports to support customer retention analysis.

## Author

saranya S
