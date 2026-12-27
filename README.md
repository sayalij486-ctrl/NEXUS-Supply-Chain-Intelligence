# Smart Supply Chain & Logistics Intelligence

An advanced beginner-friendly Data Analyst portfolio project using Python, Pandas, Streamlit, Plotly and MySQL.

## Included
- 1,500 generated company-style order records (`data/supply_chain_orders.csv`)
- Interactive dashboard with KPI cards and four analysis tabs
- City, category, supplier and date filters
- Monthly revenue, regional revenue, delivery status, supplier and product analysis
- Searchable order table and CSV export
- MySQL schema and 7 analytical SQL queries

## Run on Windows 11
1. Extract the ZIP.
2. Open the extracted folder in VS Code.
3. Open Terminal > New Terminal.
4. Run:
   ```bash
   python -m venv venv
   ```
5. Activate environment:
   ```bash
   .\venv\Scripts\activate
   ```
6. Install libraries:
   ```bash
   python -m pip install -r requirements.txt
   ```
7. Start dashboard:
   ```bash
   python -m streamlit run app.py
   ```

## Dataset fields
Order dates, customer city, region, product, category, quantity, price, discount, revenue, product cost, shipping cost, supplier, warehouse, promised and actual delivery days, delivery status and estimated profit.

## MySQL
- Create database/table using `sql/schema.sql`.
- Import `data/supply_chain_orders.csv` into the table using MySQL Workbench Table Data Import Wizard.
- Run queries from `sql/analysis_queries.sql`.

## Important data note
The dataset is synthetic and generated for portfolio demonstration. It is not a real company's confidential or live operational data. Profit is an estimate calculated as sales minus product cost and shipping cost. This first version provides descriptive analytics; predictive ML and Power BI report can be added as a next phase.
