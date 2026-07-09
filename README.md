# 📈 Sales Forecasting Analytics Platform

A comprehensive Machine Learning and Business Intelligence platform for retail sales forecasting, anomaly detection, customer/product segmentation, and interactive analytics.

Built as part of an internship project, this application demonstrates a complete end-to-end data analytics workflow—from raw data preprocessing and machine learning model development to an interactive web dashboard deployed on Streamlit Community Cloud.

---

# 🌐 Live Demo

# 🌐 Live Demo

<p align="center">
  <a href="https://salesforecasting-karunya.streamlit.app/">
    <img src="https://static.streamlit.io/badges/streamlit_badge_black_white.svg" height="55"/>
  </a>
</p>

<p align="center">
  <b>Click the badge above to open the live application.</b>
</p> 

---

# 📂 GitHub Repository

### https://github.com/karun-16/SalesForecasting_Karunya

---

# 📖 Project Overview

This project analyzes retail sales data to generate meaningful business insights using statistical analysis, machine learning, and interactive visualizations.

The platform enables users to:

- Analyze historical sales
- Forecast future sales
- Detect anomalies
- Segment products based on demand
- Compare forecasting models
- Visualize business KPIs
- Upload custom datasets for exploratory analysis

The project combines Data Science, Machine Learning, and Business Analytics into a modern interactive dashboard.

---

# ✨ Features

## 📊 Executive Dashboard

- Interactive KPI Dashboard
- Revenue Overview
- Sales Trends
- Category Performance
- Best Performing Forecast Model
- Executive Business Insights

---

## 📈 Sales Forecasting

Implemented multiple forecasting approaches:

- SARIMA
- Prophet
- XGBoost

Includes:

- Monthly Sales Forecast
- Product Category Forecast
- Regional Sales Forecast
- Actual vs Predicted Visualization

---

## 🎯 Product Segmentation

K-Means clustering based product demand analysis.

Features include:

- Customer/Product Segmentation
- Cluster Distribution
- Product Summary
- Demand Analysis

---

## 🚨 Anomaly Detection

Implemented two anomaly detection techniques:

### Isolation Forest

- Automatic anomaly identification
- Business outlier detection

### Z-Score Method

- Statistical anomaly detection
- Comparative visualization

---

## 🏆 Model Performance Comparison

Compare forecasting models using:

- MAE
- RMSE
- MAPE

Automatically identifies the best-performing forecasting model.

---

## 📁 Custom Dataset Upload

Users can upload their own retail sales CSV files.

The application automatically:

- Reads the dataset
- Validates the structure
- Performs preprocessing
- Generates exploratory analytics

> **Note:** Forecasting and model evaluation currently use the pre-trained models built on the included Superstore dataset. Custom dataset upload currently supports exploratory analysis, with retraining planned as a future enhancement.

---

## 📱 Fully Responsive Dashboard

Optimized for:

- Desktop
- Laptop
- Tablet
- Mobile Devices

Built using modern responsive layouts.

---

# 🖼 Dashboard Pages

The application includes:

- 🏠 Landing Page
- 📊 Executive Dashboard
- 📈 Forecasting
- 🎯 Product Segmentation
- 🚨 Anomaly Detection
- 🏆 Model Performance
- ℹ About Project

---

# 📁 Project Structure

```text
SalesForecasting_Karunya/
│
├── analysis.ipynb
├── app.py
├── README.md
├── requirements.txt
├── train.csv
├── vgsales.csv
│
├── assets/
│
├── charts/
│   ├── eda/
│   ├── decomposition/
│   ├── forecasting/
│   ├── anomaly/
│   ├── clustering/
│   └── dashboard/
│
├── dashboard/
│   ├── app.py
│   ├── components/
│   ├── pages/
│   ├── styles/
│   ├── utils/
│   ├── data/
│   ├── models/
│   └── .streamlit/
│
├── models/
│
└── outputs/
```

---

# 🤖 Machine Learning Models

## Forecasting

- SARIMA
- Prophet
- XGBoost

---

## Anomaly Detection

- Isolation Forest
- Z-Score Method

---

## Segmentation

- K-Means Clustering

---

# 📊 Business Analytics

The dashboard provides insights including:

- Total Sales
- Average Order Value
- Highest Sale
- Lowest Sale
- Sales Trend
- Category Revenue
- Product Segmentation
- Forecast Accuracy
- Business Recommendations

---

# 🛠 Technologies Used

### Programming

- Python

### Data Analysis

- Pandas
- NumPy

### Machine Learning

- Scikit-Learn
- XGBoost
- Prophet
- Statsmodels

### Visualization

- Plotly
- Matplotlib

### Dashboard

- Streamlit

### Development

- Jupyter Notebook

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/karun-16/SalesForecasting_Karunya.git
```

Navigate into the project

```bash
cd SalesForecasting_Karunya
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run dashboard/app.py
```

---

# 📌 Project Workflow

1. Data Collection
2. Data Cleaning
3. Exploratory Data Analysis
4. Feature Engineering
5. Time Series Decomposition
6. Forecasting
7. Product Segmentation
8. Anomaly Detection
9. Model Evaluation
10. Dashboard Development
11. Deployment

---

# 📈 Current Project Status

| Module | Status |
|----------|----------|
| Exploratory Data Analysis | ✅ Completed |
| Time Series Decomposition | ✅ Completed |
| Sales Forecasting | ✅ Completed |
| Regional Forecasting | ✅ Completed |
| Product Forecasting | ✅ Completed |
| Anomaly Detection | ✅ Completed |
| Product Segmentation | ✅ Completed |
| Model Comparison | ✅ Completed |
| Interactive Dashboard | ✅ Completed |
| Streamlit Deployment | ✅ Completed |

---

# 🔮 Future Enhancements

- Automatic model retraining for uploaded datasets
- Authentication and user accounts
- Export reports as PDF
- Interactive filtering
- Cloud database integration
- Real-time forecasting
- Automated scheduled predictions
- AI-powered business recommendations

---

# 👨‍💻 Author

**Karunya M**

GitHub

https://github.com/karun-16

---

# 📄 License

This project is developed for educational, research, and internship purposes.

---

# ⭐ Support

If you found this project useful, consider giving the repository a ⭐ on GitHub.