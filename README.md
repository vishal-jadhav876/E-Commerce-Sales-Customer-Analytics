# 🛒 E-Commerce Sales & Customer Analytics

### End-to-End Data Analytics Project | PostgreSQL • SQL • Python • Power BI

![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-4169E1)
![Python](https://img.shields.io/badge/Python-3.x-3776AB)
![Pandas](https://img.shields.io/badge/Library-Pandas-150458)
![Power BI](https://img.shields.io/badge/Visualization-Power%20BI-F2C811)
![Status](https://img.shields.io/badge/Project-Portfolio%20Project-success)

---

## 📌 Project Overview

This project explores the Brazilian E-Commerce Public Dataset by Olist. It brings together SQL-based database analysis, Python data analysis, and a Power BI dashboard to examine sales, customers, products, payments, orders, delivery performance, reviews, and sellers.

The goal is to turn raw e-commerce data into clear business metrics and visual insights.

## 🎯 Project Objectives

- Examine overall order and payment performance.
- Track monthly payment value and item revenue.
- Identify leading product categories.
- Explore customer distribution by city and state.
- Compare payment methods.
- Review order status and delivery performance.
- Understand customer review-score distribution.
- Analyze seller-level sales performance.
- Present key metrics and trends in Power BI.

## 🧰 Tools & Technologies

| Tool / Technology | Use in this project |
|---|---|
| PostgreSQL | Relational database |
| SQL | Table creation, querying, and business analysis |
| Python | Data analysis workflow |
| Pandas | Data loading, cleaning checks, joins, and aggregation |
| Matplotlib | Charts and visualizations |
| Power BI | Interactive dashboard |
| CSV | Source datasets and analysis outputs |

## 🗂️ Repository Structure

```text
E-Commerce-Sales-Customer-Analytics/
│
├── Dataset/
│   ├── olist_customers_dataset.csv
│   ├── olist_geolocation_dataset.csv
│   ├── olist_orders_dataset.csv
│   ├── olist_order_items_dataset.csv
│   ├── olist_order_payments_dataset.csv
│   ├── olist_order_reviews_dataset.csv
│   ├── olist_products_dataset.csv
│   ├── olist_sellers_dataset.csv
│   └── product_category_name_translation.csv
│
├── Power BI/
│   ├── dashboard.png
│   └── E-Commerce-Sales-Customer-Analytics.pbix
│
├── Python/
│   ├── ecommerce_analysis.py
│   ├── outputs/
│   │   ├── category_analysis.csv
│   │   ├── customer_city_analysis.csv
│   │   ├── customer_spending_analysis.csv
│   │   ├── data_quality_report.csv
│   │   ├── delivery_performance.csv
│   │   ├── monthly_sales.csv
│   │   ├── order_status_analysis.csv
│   │   ├── overall_kpis.csv
│   │   ├── payment_analysis.csv
│   │   ├── review_score_distribution.csv
│   │   └── seller_analysis.csv
│   │
│   └── screenshots/
│       ├── monthly_sales.png
│       ├── order_status_analysis.png
│       ├── payment_method_analysis.png
│       ├── review_score_distribution.png
│       ├── top_10_categories.png
│       └── top_10_customer_cities.png
│
├── SQL/
│   ├── ecommerce_customer_sales_analysis.sql
│   └── ecommerce_data_analysis.sql
│
└── README.md
