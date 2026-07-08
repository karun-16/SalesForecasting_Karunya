# Sales Forecasting Analytics Dashboard

## Overview
This is a comprehensive, production-grade Streamlit application designed for Sales Forecasting, Product Segmentation, and Anomaly Detection. Built with professional UI/UX principles, this dashboard acts as a robust Business Intelligence platform, consuming pre-generated datasets from an ML pipeline.

## Features
- **Executive Dashboard:** High-level overview of sales performance and business KPIs.
- **Sales Forecasting:** Interactive visualization of historical data against predicted future trends.
- **Product Segmentation:** Behavioral clustering of product categories, providing insights into order values and sales volumes.
- **Anomaly Detection:** Identification of irregular sales patterns using statistical models.
- **Model Performance:** Detailed metrics comparing different forecasting models (e.g., RMSE, MAE).
- **Professional UI:** Custom CSS styling, responsive layout, and modern data visualization using Plotly.

## Folder Structure

```text
dashboard/
├── app.py                     # Main entry point for the Streamlit app
├── pages/                     # Individual dashboard pages
│   ├── dashboard.py
│   ├── forecasting.py
│   ├── anomalies.py
│   ├── clustering.py
│   ├── model_performance.py
│   └── about.py
├── components/                # Reusable UI components
│   ├── sidebar.py
│   ├── metrics.py
│   ├── charts.py
│   ├── tables.py
│   ├── cards.py
│   └── header.py
├── utils/                     # Utility functions for data loading and formatting
│   ├── data_loader.py
│   ├── helpers.py
│   ├── formatting.py
│   ├── cache.py
│   └── constants.py
├── styles/                    # Custom CSS styling
│   ├── style.css
│   └── theme.py
├── assets/                    # Static assets (images, icons)
├── data/                      # Dataset folder containing all CSV files
└── README.md                  # Project documentation
```

## Installation

1. Clone or download the repository.
2. Ensure you have Python 3.8+ installed.
3. Install the required dependencies:
   ```bash
   pip install streamlit pandas plotly
   ```

## Running the Dashboard

Navigate to the `dashboard` directory and run the following command:
```bash
streamlit run app.py
```

## Data Requirements
The dashboard relies on several CSV files located in the `data/` directory:
- `sales_data.csv`
- `monthly_sales.csv`
- `weekly_sales.csv`
- `anomaly_results.csv`
- `forecast_results.csv`
- `comparison_metrics.csv`
- `product_clusters.csv`
- `product_summary.csv`

Missing files will trigger a warning, but the application will continue to function for available pages.

## Technologies Used
- **Streamlit:** Web application framework
- **Pandas:** Data manipulation and analysis
- **Plotly:** Interactive charting and graphing
- **CSS3:** Custom application styling
