```markdown
# 🛒 E-Commerce Sales & Customer Analytics

### End-to-End Data Analytics Project
**PostgreSQL | SQL | Python | Pandas | Matplotlib | Power BI**

![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-blue)
![Python](https://img.shields.io/badge/Language-Python-yellow)
![Pandas](https://img.shields.io/badge/Library-Pandas-purple)
![Power BI](https://img.shields.io/badge/Visualization-Power%20BI-orange)
![Project](https://img.shields.io/badge/Project-Data%20Analytics-success)

---

# 📌 1. Project Overview

E-Commerce Sales & Customer Analytics is an end-to-end data analytics project focused on analyzing Brazilian E-Commerce business data.

The project uses the Brazilian E-Commerce Public Dataset by Olist to understand sales performance, customer purchasing behavior, product categories, payment methods, order status, delivery performance, customer reviews, and seller performance.

The project combines PostgreSQL, SQL, Python, Pandas, Matplotlib, and Power BI to transform raw datasets into meaningful business insights.

The main objective is to perform data cleaning, data quality assessment, exploratory data analysis, SQL-based analysis, and interactive dashboard development.

---

# 🎯 2. Project Objectives

The main objectives of this project are:

- Analyze overall E-Commerce sales performance.
- Calculate total revenue and payment value.
- Understand monthly sales trends.
- Identify top-performing product categories.
- Analyze customer distribution across cities and states.
- Understand customer purchasing behavior.
- Analyze different payment methods.
- Evaluate order status and completion patterns.
- Analyze delivery performance and delays.
- Understand customer satisfaction through review scores.
- Identify high-performing sellers.
- Develop an interactive Power BI dashboard.
- Generate meaningful business insights for decision-making.

---

# 🛠️ 3. Tools & Technologies

| Technology | Purpose |
|---|---|
| PostgreSQL | Relational Database Management |
| SQL | Data Extraction and Business Analysis |
| Python | Data Analysis and Processing |
| Pandas | Data Cleaning and Manipulation |
| Matplotlib | Data Visualization |
| Power BI | Interactive Dashboard Development |
| CSV | Dataset Storage |
| GitHub | Project Version Control and Portfolio |

---

# 📁 4. Dataset Information

**Dataset Name:** Brazilian E-Commerce Public Dataset by Olist

The project uses nine CSV datasets containing information about customers, orders, products, sellers, payments, reviews, and geographical locations.

### Dataset Description

| Dataset | Description |
|---|---|
| olist_customers_dataset.csv | Customer IDs, cities, states, and location information |
| olist_geolocation_dataset.csv | Geographical coordinates and location details |
| olist_orders_dataset.csv | Order IDs, customer IDs, status, and timestamps |
| olist_order_items_dataset.csv | Product IDs, seller IDs, prices, and freight values |
| olist_order_payments_dataset.csv | Payment types, installments, and payment values |
| olist_order_reviews_dataset.csv | Customer review scores and review information |
| olist_products_dataset.csv | Product categories and product specifications |
| olist_sellers_dataset.csv | Seller IDs and seller location information |
| product_category_name_translation.csv | Product category translation into English |

---

# 🗂️ 5. Project Folder Structure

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
│   │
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
```

---

# 🗄️ 6. PostgreSQL Database & SQL Analysis

PostgreSQL is used for database management and structured data analysis.

### Database Tables

The project creates nine relational tables:

1. Customers
2. Geolocation
3. Orders
4. Order Items
5. Order Payments
6. Order Reviews
7. Products
8. Sellers
9. Category Translation

### SQL Analysis Performed

**1. Revenue Analysis**
- Calculate total payment revenue.
- Analyze total item sales.
- Compare sales performance.

**2. Monthly Sales Analysis**
- Group sales by month.
- Calculate monthly sales values.
- Identify sales trends.

**3. Product Category Analysis**
- Identify top 10 product categories.
- Calculate category-wise sales.
- Compare category performance.

**4. Customer Analysis**
- Identify top 10 customer cities.
- Calculate unique customers.
- Analyze customer distribution.

**5. Order Status Analysis**
- Calculate total orders by status.
- Calculate order status percentages.
- Understand order completion patterns.

**6. Payment Analysis**
- Compare payment methods.
- Calculate total transactions.
- Calculate average payment value.

**7. Customer Review Analysis**
- Analyze review scores.
- Calculate review percentages.
- Understand customer satisfaction patterns.

### SQL Files

- `ecommerce_data_analysis.sql`
- `ecommerce_customer_sales_analysis.sql`

Both SQL files are available in the SQL folder.

---

# 🐍 7. Python Data Analysis

Python is used to perform data processing, data quality checks, business KPI calculations, exploratory data analysis, and visualization.

### Python Libraries

- Pandas
- Matplotlib
- Pathlib
- Warnings

### Data Analysis Workflow

**Step 1: Data Loading**

Load all nine CSV datasets using Pandas.

**Step 2: Data Quality Assessment**

- Check dataset dimensions.
- Identify duplicate records.
- Calculate missing values.
- Generate data quality reports.

**Step 3: Data Transformation**

- Convert date columns into datetime format.
- Convert numerical columns into appropriate data types.
- Merge related datasets.
- Prepare data for business analysis.

**Step 4: Business KPI Calculation**

Calculate important business metrics:

- Total Orders
- Delivered Orders
- Unique Customers
- Item Revenue
- Total Payment Value
- Average Payment Value per Order
- Delivered Order Rate

**Step 5: Exploratory Data Analysis**

Perform detailed analysis of:

- Monthly Sales
- Product Categories
- Customer Cities
- Customer Spending
- Payment Methods
- Order Status
- Delivery Performance
- Customer Reviews
- Seller Performance

**Step 6: Data Visualization**

Create charts using Matplotlib to understand business trends and patterns.

**Step 7: Export Results**

Save analysis results as CSV files inside the outputs folder.

---

# 📊 8. Power BI Dashboard

An interactive Power BI dashboard is included in this project to present E-Commerce business information visually.

### Dashboard Preview

![Power BI Dashboard](Power%20BI/dashboard.png)

### Power BI Report

The Power BI report file is available here:

`Power BI/E-Commerce-Sales-Customer-Analytics.pbix`

The dashboard preview is included in the repository as an image.

---

# 📈 9. Python Data Visualization

The following charts are included in the project.

### 1. Monthly Sales Analysis

Analyzes monthly payment value based on order purchase month.

![Monthly Sales](Python/screenshots/monthly_sales.png)

---

### 2. Order Status Analysis

Shows the distribution of orders across different order statuses.

![Order Status](Python/screenshots/order_status_analysis.png)

---

### 3. Payment Method Analysis

Visualizes the different payment methods used by customers.

![Payment Method](Python/screenshots/payment_method_analysis.png)

---

### 4. Customer Review Score Analysis

Shows the distribution of customer review scores.

![Customer Reviews](Python/screenshots/review_score_distribution.png)

---

### 5. Top 10 Product Categories

Identifies the top 10 product categories based on item revenue.

![Top Categories](Python/screenshots/top_10_categories.png)

---

### 6. Top 10 Customer Cities

Identifies the top 10 cities based on unique customer counts.

![Top Customer Cities](Python/screenshots/top_10_customer_cities.png)

---

# 📤 10. Python Analysis Output Files

The Python analysis generates the following CSV reports:

| Output File | Description |
|---|---|
| overall_kpis.csv | Overall business KPI summary |
| data_quality_report.csv | Dataset quality information |
| monthly_sales.csv | Monthly payment value analysis |
| category_analysis.csv | Product category analysis |
| customer_city_analysis.csv | Customer city analysis |
| customer_spending_analysis.csv | Customer spending analysis |
| payment_analysis.csv | Payment method analysis |
| order_status_analysis.csv | Order status distribution |
| delivery_performance.csv | Delivery performance summary |
| review_score_distribution.csv | Customer review analysis |
| seller_analysis.csv | Seller performance analysis |

---

# 💡 11. Business Questions Explored

This project explores important business questions:

1. What is the total payment revenue?
2. How does payment value change over time?
3. Which product categories generate the highest item revenue?
4. Which cities have the largest customer base?
5. Which payment methods are most commonly used?
6. What percentage of orders belong to each order status?
7. How long does delivery take?
8. How many orders arrive after the estimated delivery date?
9. What is the distribution of customer review scores?
10. Which sellers generate the highest item revenue?
11. What is the average payment value per order?
12. What is the delivered order rate?

---

# 📌 12. Business Value

The analysis helps understand different aspects of E-Commerce operations.

**Sales Performance:** Understand revenue trends and monthly business performance.

**Customer Insights:** Identify customer locations and purchasing patterns.

**Product Performance:** Understand which categories contribute the most item revenue.

**Payment Insights:** Evaluate customer payment preferences.

**Order Management:** Understand order status distribution and completion.

**Delivery Analysis:** Evaluate delivery timelines and delays.

**Customer Satisfaction:** Understand review scores and customer feedback patterns.

**Seller Performance:** Compare seller performance based on items sold and item revenue.

---

# 🚀 13. How to Run the Project

### Prerequisites

Install the following tools:

- Python 3
- PostgreSQL
- pgAdmin 4
- Power BI Desktop

### Step 1: Clone Repository

```bash
git clone https://github.com/vishal-jadhav876/E-Commerce-Sales-Customer-Analytics.git
```

### Step 2: Install Python Libraries

```bash
pip install pandas matplotlib
```

### Step 3: Set Up PostgreSQL

1. Open pgAdmin 4.
2. Create a new database.
3. Open Query Tool.
4. Execute `ecommerce_data_analysis.sql`.
5. Import the nine CSV datasets into their corresponding tables.
6. Execute `ecommerce_customer_sales_analysis.sql`.

### Step 4: Run Python Analysis

Run the Python analysis script:

```bash
python ecommerce_analysis.py
```

Make sure the dataset and output folder paths are correctly configured before execution.

### Step 5: Open Power BI Dashboard

1. Open Power BI Desktop.
2. Open the PBIX file.
3. Review the dashboard and visualizations.

---

# 🎓 14. Skills Demonstrated

Through this project, I demonstrate practical knowledge of:

- PostgreSQL Database Management
- SQL Queries and Joins
- Data Extraction
- Data Cleaning
- Data Transformation
- Python Programming
- Pandas Data Analysis
- Exploratory Data Analysis (EDA)
- Data Quality Assessment
- Business KPI Calculation
- Data Visualization
- Power BI Dashboard Development
- Business Intelligence
- Analytical Thinking
- Data-Driven Decision Making

---

# 📚 15. Key Learning Outcomes

- Working with multiple relational datasets.
- Creating and managing PostgreSQL tables.
- Writing SQL queries for business analysis.
- Performing data quality checks using Python.
- Combining multiple datasets using Pandas.
- Calculating business performance indicators.
- Creating meaningful data visualizations.
- Developing interactive Power BI reports.
- Organizing an end-to-end analytics project.
- Publishing projects using GitHub.

---

# 👨‍💻 16. About Me

## Vishal Jadhav

**Aspiring Data Analyst**

Interested in Data Analytics, Business Intelligence, SQL, Python, PostgreSQL, and Power BI.

### Connect With Me

- GitHub: https://github.com/vishal-jadhav876
- LinkedIn: https://www.linkedin.com/in/vishal-jadhav876

---

# ⭐ Support

If you find this project useful, please consider giving this repository a star!

Thank you for visiting my project.

**Developed by Vishal Jadhav**
```

### एक महत्त्वाची गोष्ट

तुझ्या ZIP मधील Python Script मध्ये Folder Paths मध्ये काही mismatch आहेत:
- Script `dataset` शोधते, पण तुझ्या Folder चे नाव `Dataset` आहे.
- Script Output आणि Screenshots साठी वेगळे Paths वापरते.

म्हणून README मध्ये Run करण्यापूर्वी Paths तपासण्याची सूचना दिली आहे.

**आता हा README वापर.** Images GitHub वर दिसण्यासाठी त्यांचे प्रत्यक्ष Files सुद्धा Repository मध्ये असणे आवश्यक आहे.
