# SaaS Subscription Analytics – Customer Churn & Revenue Intelligence

## Overview

SaaS Subscription Analytics is a data analytics project focused on understanding customer behavior, subscription retention, revenue trends, and churn patterns in a Software-as-a-Service (SaaS) business model.

The project combines SQL-based business reporting with Python-powered Exploratory Data Analysis (EDA) to generate actionable insights from customer subscription and usage data.

---

## Problem Statement

Subscription-based businesses rely heavily on customer retention and recurring revenue. Identifying churn risks, understanding customer engagement, and monitoring Monthly Recurring Revenue (MRR) are critical for sustainable growth.

This project analyzes SaaS customer data to answer key business questions:

* Which subscription plans generate the most revenue?
* What is the customer churn rate across segments?
* Which customer groups are most likely to churn?
* How does customer retention change over time?
* Which product features are used most frequently?
* How can at-risk customers be identified early?

---

## Dataset

A synthetic SaaS dataset was generated to simulate real-world subscription analytics workflows.

### Data Volume

* 800+ Customers
* 800+ Subscription Records
* 25,000+ Usage Events
* Multiple Countries and Company Segments

### Tables

#### Customers

* Customer ID
* Company Name
* Country
* Company Size
* Signup Date
* Subscription Plan

#### Subscriptions

* Customer ID
* Plan Type
* Monthly Recurring Revenue (MRR)
* Subscription Start Date
* Subscription End Date
* Subscription Status

#### Usage Logs

* Customer ID
* Feature Used
* Session Duration
* Activity Date

---

## Technology Stack

### Programming

* Python

### Data Analysis

* Pandas
* NumPy

### Visualization

* Matplotlib
* Seaborn

### Database

* SQLite

### Development Environment

* Jupyter Notebook
* VS Code

---

## Project Structure

```text
saas-churn-analytics/
│
├── data/
│   ├── customers.csv
│   ├── subscriptions.csv
│   ├── usage_logs.csv
│   └── generate_data.py
│
├── db/
│   ├── saas_analytics.db
│   └── load_to_sqlite.py
│
├── sql/
│   ├── 01_revenue_by_plan.sql
│   ├── 02_churn_by_plan.sql
│   ├── 03_revenue_by_country.sql
│   ├── 04_engagement_by_plan.sql
│   ├── 05_at_risk_customers.sql
│   └── run_queries.py
│
├── notebooks/
│   └── eda_analysis.ipynb
│
├── README.md
├── requirements.txt
└── .gitignore
```

## SQL Analytics Performed

### Revenue Analysis

* Revenue by subscription plan
* Revenue by country
* Average revenue per customer

### Churn Analysis

* Churn rate by plan
* Churn rate by company size
* Customer segmentation

### Engagement Analysis

* Active user tracking
* Session duration analysis
* Feature adoption analysis

### Customer Risk Detection

* Identification of inactive customers
* At-risk customer monitoring
* Usage-based churn indicators

---

## Exploratory Data Analysis (EDA)

### Monthly Recurring Revenue (MRR) Trend

Visualized recurring revenue growth over time to understand business expansion patterns.

### Cohort Retention Analysis

Built customer retention heatmaps to evaluate long-term customer engagement across signup cohorts.

### Feature Usage Analysis

Analyzed product feature adoption and customer interaction behavior.

### Churn by Company Size

Compared churn rates across different customer segments to identify high-risk groups.

---

## Key Insights

* Customer retention remained above 70% across most cohorts after 12 months.
* Smaller organizations exhibited higher churn rates compared to larger businesses.
* Product feature usage was distributed relatively evenly across customers.
* Active MRR demonstrated consistent growth throughout the analysis period.
* Cohort retention analysis revealed strong long-term customer engagement.

---

## Business Impact

This project demonstrates how data analytics can support:

* Customer retention strategies
* Revenue forecasting
* Product adoption analysis
* Churn prediction initiatives
* Business intelligence reporting

---

## Skills Demonstrated

* Exploratory Data Analysis (EDA)
* SQL Querying
* Database Management
* Data Visualization
* Business Analytics
* Customer Segmentation
* Revenue Analysis
* Churn Analytics
* Python Programming

---

## Future Improvements

* Churn Prediction using Machine Learning
* Interactive Power BI Dashboard
* Customer Lifetime Value (CLV) Analysis
* Revenue Forecasting Models
* Real-time Analytics Pipeline

---

## Author

**Rudra Mukherjee**

Computer Science & Engineering Student
Amity University
