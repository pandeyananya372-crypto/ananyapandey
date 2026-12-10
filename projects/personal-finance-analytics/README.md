# Personal Finance Analytics

A Python project that cleans transaction data, summarizes spending, and creates charts to help understand personal spending patterns.

## Features

- Reads a transaction CSV file
- Cleans column names and converts dates and amounts
- Handles missing values and duplicate transaction IDs
- Summarizes spending by category, payment method, and month
- Separates income and expenses when a `Type` column is available
- Saves cleaned data and summary CSV files
- Creates monthly and category-wise charts

## Tech stack

Python, Pandas, Matplotlib

## Setup

```bash
python -m pip install -r requirements.txt
```

## Run

From this project folder:

```bash
python analysis.py --input data/sample_transactions.csv
```

To analyze your own file:

```bash
python analysis.py --input data/your_transactions.csv
```

Your CSV should contain at least `Date` and `Amount_INR` (or `Amount`). Optional columns include `Transaction_ID`, `Category`, `Type`, `Payment_Method`, `Description`, and `City`.

## Outputs

The script creates an `outputs/` folder containing cleaned transactions, category and monthly summaries, and PNG charts.

## Sample data

The included sample CSV is fictional and provided only to demonstrate the workflow. Do not use it as real financial information.

## Learning outcomes

This project demonstrates data cleaning, date handling, grouping and aggregation, exploratory data analysis, and data visualization.

## Next improvements

- Add a Streamlit dashboard
- Add budget-versus-actual analysis
- Add tests and support for more bank statement formats
