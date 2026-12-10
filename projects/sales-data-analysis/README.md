# Sales Data Analysis

A small Python and Pandas project for exploring retail sales data and producing business-focused summaries and charts.

## Questions explored

- Which products generate the most revenue?
- Which regions contribute the most sales?
- How do sales change month by month?
- What is the average order value?

## Tech stack

Python, Pandas, Matplotlib

## Run locally

```bash
python -m pip install -r requirements.txt
python analysis.py --input data/sample_sales.csv
```

The script writes cleaned data, summary CSV files, and charts to the `outputs/` directory.

## Input format

Required columns: `Order_ID`, `Order_Date`, `Product`, `Region`, `Quantity`, `Unit_Price`.

## Sample data

The sample orders are fictional and intended for learning and demonstration only.
