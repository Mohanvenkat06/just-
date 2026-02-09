# ML Model Performance & Sales Dashboard (Flask)

This project is a Flask web app that visualizes **major ML model scores** (accuracy, precision, recall, F1) alongside insights from a **1,000-row sales dataset**. It runs locally in your browser at `http://127.0.0.1:5000`.

## Features

- Interactive Plotly charts for model comparisons and sales trends.
- 1,000-row synthetic sales dataset (CSV) in the **sales domain**.
- Clean Bootstrap UI with summary KPIs and model score table.

## Project Structure

```
.
├── app.py
├── data/
│   └── sales_1000.csv
├── templates/
│   └── index.html
├── static/
└── requirements.txt
```

## How to Run (Localhost)

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Then open your browser and visit:

```
http://127.0.0.1:5000
```

## Notes

- The dashboard uses Plotly for better interactive charts.
- All data is stored in `data/sales_1000.csv` (1,000 rows).
- You can replace the CSV with your own sales data (same columns).
