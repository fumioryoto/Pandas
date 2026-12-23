# Meet the datasets

Everything is fictional. No accounts, keys or downloads are needed to study. Prices use whole Bangladeshi taka (BDT). A sale of 2 pens at 15 each brings in 30. For this lab **only Paid rows contribute revenue**. A cancelled or fully returned purchase contributes zero. There are no partial refunds, taxes, fees or discounts unless a lesson explicitly simulates them.

| File | What one row means | Columns and relationships |
|---|---|---|
| orders.csv | One single-product order, 1,200 rows, Jan 1–Jun 29, 2025 | Unique order_id, date of order, customer_id, product_id, qty in pieces, unit_price at sale, channel (Store/Web), status (Paid/Cancelled/Returned) |
| products.csv | One catalog item, 9 rows | Unique product_id, product name, category and current unit_price. Use order prices for historical revenue. Glue has no orders. |
| customers.csv | One customer, 100 rows | Unique four-character customer_id, city and segment. Read IDs as strings to keep initial zeros. |
| messy.csv | One raw export record, 12 rows | order_id, city, qty, price per piece as text, date and status. Contains a repeated record, missing fields, spelling variations and impossible values. Separate practice data. |
| loans.csv | One library checkout record, 182 raw rows | loan_id, branch, genre, checkout and returned dates. Blank returned means still out as of 2025-04-30. Exact duplicates are export errors. |
| large/sales_N.csv | One single-item sale attempt, N rows in random date order in 2025 | Unique numeric sale_id, date, city, product_id, qty, unit_price and status (Paid/Cancelled). A separate simulation. Do not append it to orders. |

Dates are local calendar dates in YYYY-MM-DD format. IDs identify things, even when they look like numbers. The sales files have the same prefix of records at different scales. Never stack two sizes. All records are synthetic and cannot support claims about real places or people.

## Rebuild from the project folder in PowerShell

```powershell
.\.venv\Scripts\python.exe tools\make_data.py
.\.venv\Scripts\python.exe tools\make_data.py --rows 1000000
```

The first command recreates small files including the 12,003-row practice file. The second builds just the million-row challenge. The generator writes one row at a time and replaces the named files. Keep your own data elsewhere. For 5 million rows, substitute 5000000 and allow space for the CSV and any converted files.
