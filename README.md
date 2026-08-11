# Sales Performance Analysis & Visualization

A modular Python project for exploratory analysis of monthly sales, profit, and expense data. It converts business metrics into statistical summaries and visualizations for understanding performance, trends, relationships, and key financial indicators.

## Features

- Built-in sample dataset
- Custom CSV input
- Data validation and numeric type checking
- Profit margin and expense ratio calculation
- Descriptive statistics
- Monthly trend analysis
- Sales comparison
- Sales vs. profit relationship analysis
- Correlation analysis
- High-resolution chart export
- Command-line input/output options

## Tech Stack

**Python · Pandas · Matplotlib**

## Project Structure

```text
sales-performance-analysis/
├── sales_analysis.py
├── sample_data.csv
├── requirements.txt
├── README.md
├── .gitignore
└── outputs/
    ├── 01_monthly_trends.png
    ├── 02_sales_by_month.png
    ├── 03_sales_vs_profit.png
    ├── 04_correlation_heatmap.png
    └── 05_sales_distribution.png
```

## Dataset Format

A custom CSV should contain:

```csv
Month,Sales,Profit,Expenses
Jan,100,20,80
Feb,120,25,90
Mar,90,18,70
```

## Installation

```bash
git clone <your-repository-url>
cd sales-performance-analysis
pip install -r requirements.txt
```

## Run with Sample Data

```bash
python sales_analysis.py
```

## Run with Your Own CSV

```bash
python sales_analysis.py --input data.csv
```

Choose a custom output folder:

```bash
python sales_analysis.py --input data.csv --output results
```

## Generated Visualizations

### 1. Monthly Trends
Compares Sales, Profit, and Expenses across months.

### 2. Sales Performance
Shows monthly sales differences using a bar chart.

### 3. Sales vs. Profit
Visualizes the relationship between sales volume and profit.

### 4. Correlation Matrix
Examines relationships among Sales, Profit, Expenses, Profit Margin, and Expense Ratio.

### 5. Sales Distribution
Shows each month's contribution to total sales.

## Derived KPIs

**Profit Margin**

```text
Profit Margin (%) = Profit / Sales × 100
```

**Expense Ratio**

```text
Expense Ratio (%) = Expenses / Sales × 100
```

## Purpose

This project demonstrates an end-to-end exploratory data analysis workflow: loading data, validating inputs, engineering useful metrics, generating statistical summaries, identifying relationships, and exporting visual insights.
