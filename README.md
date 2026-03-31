# 📊 Sales Performance & Customer Insights Dashboard
> **Power BI | SQL · Python (Pandas) · Excel/CSV**

[![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)](https://mysql.com)
[![Excel](https://img.shields.io/badge/Excel-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)](https://microsoft.com/excel)

---

## 📋 Overview

An end-to-end **business intelligence solution** that analyzes 20,000+ retail sales records to surface revenue trends, top-performing products, and regional performance patterns. Built with Power BI for interactive visualization, SQL for data transformation, and Python for advanced analytics, this dashboard empowers business leaders to make data-driven decisions with confidence.

---

## 🎯 Key Achievements

| Metric | Result |
|--------|--------|
| Records Analyzed | **20,000+ retail sales records** |
| KPIs Tracked | Revenue · Monthly Growth · Profit Margin · Customer Segments |
| Insight Discovery | Inventory · Marketing · Revenue optimization |
| Reporting Accuracy | **Improved** via SQL + Python pipeline |

---

## 🏗️ Solution Architecture

```
Data Sources
     │
     ├── Excel/CSV Files
     ├── SQL Database
     └── REST API (optional)
          │
          ▼
┌──────────────────────┐
│  ETL Pipeline        │  ← Python (Pandas) + SQL
│  - Extract           │
│  - Transform/Clean   │
│  - Load to DW        │
└──────────┬───────────┘
           │
┌──────────▼───────────┐
│  Data Warehouse       │  ← Star Schema Model
│  (Star Schema)        │
│  FactSales + Dims     │
└──────────┬───────────┘
           │
┌──────────▼───────────┐
│  Power BI Semantic   │  ← DAX Measures & Relationships
│  Model               │
└──────────┬───────────┘
           │
┌──────────▼───────────┐
│  Interactive         │  ← Dashboards & Reports
│  Dashboards          │
└──────────────────────┘
```

---

## 📁 Project Structure

```
sales-performance-dashboard/
├── data/
│   ├── raw/
│   │   ├── sales_data.csv
│   │   └── customer_data.xlsx
│   └── processed/
│       └── sales_cleaned.csv
├── sql/
│   ├── schema.sql           ← Database & table creation
│   ├── etl_transform.sql    ← Data transformation queries
│   └── kpi_queries.sql      ← KPI calculation queries
├── python/
│   ├── data_cleaning.py
│   ├── aggregation.py
│   └── export_to_powerbi.py
├── powerbi/
│   └── SalesDashboard.pbix  ← Power BI report file
├── reports/
│   └── screenshots/
│       ├── revenue_overview.png
│       ├── product_performance.png
│       ├── regional_map.png
│       └── customer_segments.png
├── requirements.txt
└── README.md
```

---

## ⚙️ Dashboard Features

### KPI Cards
- 💰 **Total Revenue** — Current period vs. previous
- 📈 **Monthly Growth Rate** — MoM % change
- 📊 **Profit Margin** — Gross and net margin %
- 👥 **Active Customers** — Unique buyer count

### Visualizations

| Visual | Description |
|--------|-------------|
| Revenue Trend Line | Monthly revenue over 12 months |
| Top 10 Products | Bar chart ranked by revenue |
| Regional Sales Map | Geo-heat map by state/region |
| Customer Segments | Donut chart by segment |
| Profit Waterfall | Net profit decomposition |
| Sales vs Target | Bullet chart comparison |

### Filters & Slicers
- Date Range (Year / Quarter / Month)
- Product Category
- Sales Region
- Customer Segment

---

## 🔧 DAX Measures

```dax
-- Total Revenue
Total Revenue = SUM(FactSales[Revenue])

-- Month-over-Month Growth
MoM Growth % = 
VAR CurrentMonth = [Total Revenue]
VAR PrevMonth    = CALCULATE([Total Revenue], DATEADD('Date'[Date], -1, MONTH))
RETURN DIVIDE(CurrentMonth - PrevMonth, PrevMonth, 0)

-- Profit Margin
Profit Margin % = DIVIDE(SUM(FactSales[Profit]), SUM(FactSales[Revenue]), 0)

-- Running Total
Running Total Revenue = CALCULATE([Total Revenue], DATESYTD('Date'[Date]))
```

---

## 🚀 Getting Started

```bash
# 1. Clone repository
git clone https://github.com/PRAVEENAYYAPPAN28/sales-performance-dashboard.git
cd sales-performance-dashboard

# 2. Set up Python environment
pip install -r requirements.txt

# 3. Run ETL pipeline
python python/data_cleaning.py
python python/aggregation.py

# 4. Run SQL transformations
mysql -u root -p < sql/schema.sql
mysql -u root -p < sql/etl_transform.sql

# 5. Open Power BI file
# Open powerbi/SalesDashboard.pbix in Power BI Desktop
# Refresh data source connections
```

---

## 📦 Requirements

```
pandas>=2.0.0
numpy>=1.24.0
sqlalchemy>=2.0.0
openpyxl>=3.1.0
matplotlib>=3.7.0
```

---

## 👤 Author

**Praveena Ayyappan**  
Data Analyst & BI Developer | praveenayyappan28@gmail.com

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.
