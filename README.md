# Sales Performance Dashboard — Internship Task 1

## Project Overview
This project analyzes a 200-row cleaned retail sales dataset and presents interactive sales KPIs, revenue trends, product performance, customer purchasing behavior, and regional performance in Power BI.

The internship brief requires Task 1 to include data cleaning/preprocessing, sales KPI analysis, interactive charts, regional sales analysis, product performance, and business insights. Required deliverables are a public GitHub repository, source code/Jupyter Notebook, Power BI/Tableau dashboard, README documentation, and Business Insights PDF report. 

## Dataset
- 200 sales transactions
- 2025 transaction dates
- Regions: North, South, East, West
- Product categories: Electronics, Home & Kitchen, Fashion, Beauty
- Measures: quantity, unit price, discount, sales
- Dimensions: city, customer type, payment method

## Tools
Power BI, DAX, Python/Pandas, Excel/CSV, GitHub

## DAX Measures
```DAX
Total Sales =
SUM(Sheet1[Sales_INR])

Total Orders =
DISTINCTCOUNT(Sheet1[Order_ID])

Total Quantity =
SUM(Sheet1[Quantity])

Average Order Value =
DIVIDE([Total Sales], [Total Orders])

Average Unit Price =
AVERAGE(Sheet1[Unit_Price_INR])
```

## Dashboard Pages
1. Sales Overview
2. Product Performance
3. Regional & Customer Analysis
4. Sales Insights

## Key Results
- Total Sales: ₹927,304.20
- Total Orders: 200
- Units Sold: 567
- Average Order Value: ₹4,636.52
- Average Unit Price: ₹1,715.50
- Highest-sales region: East
- Highest-sales category: Electronics
- Top product: Smart Watch

## Business Recommendations
1. Prioritize inventory and promotions for the strongest-performing region and product category.
2. Use top-product performance to guide replenishment and campaign placement.
3. Compare discount levels with sales before increasing discount depth.
4. Tailor marketing to new and returning customer groups.
5. Monitor payment-method mix to improve checkout convenience.

## Submission Checklist
- Power BI dashboard (.pbix)
- Cleaned dataset
- Python/Jupyter analysis
- README
- Business Insights PDF
- Public GitHub repository
- Power BI live/share URL, where appropriate
