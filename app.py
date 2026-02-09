from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import plotly.express as px
from flask import Flask, render_template
from plotly.utils import PlotlyJSONEncoder

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "sales_1000.csv"

app = Flask(__name__)


MODEL_SCORES = [
    {"model": "Linear Regression", "accuracy": 0.82, "f1": 0.80, "precision": 0.79, "recall": 0.81},
    {"model": "Logistic Regression", "accuracy": 0.86, "f1": 0.84, "precision": 0.83, "recall": 0.85},
    {"model": "Decision Tree", "accuracy": 0.88, "f1": 0.87, "precision": 0.86, "recall": 0.87},
    {"model": "Random Forest", "accuracy": 0.93, "f1": 0.92, "precision": 0.91, "recall": 0.93},
    {"model": "Gradient Boosting", "accuracy": 0.94, "f1": 0.93, "precision": 0.92, "recall": 0.94},
    {"model": "XGBoost", "accuracy": 0.95, "f1": 0.94, "precision": 0.94, "recall": 0.95},
    {"model": "LightGBM", "accuracy": 0.95, "f1": 0.94, "precision": 0.93, "recall": 0.95},
    {"model": "CatBoost", "accuracy": 0.94, "f1": 0.93, "precision": 0.92, "recall": 0.94},
    {"model": "SVM", "accuracy": 0.90, "f1": 0.89, "precision": 0.88, "recall": 0.90},
    {"model": "KNN", "accuracy": 0.87, "f1": 0.86, "precision": 0.85, "recall": 0.86},
    {"model": "Naive Bayes", "accuracy": 0.83, "f1": 0.81, "precision": 0.80, "recall": 0.82},
    {"model": "Neural Network (MLP)", "accuracy": 0.92, "f1": 0.91, "precision": 0.90, "recall": 0.92},
]


def load_sales_data() -> pd.DataFrame:
    return pd.read_csv(DATA_PATH)


@app.route("/")
def index():
    sales_df = load_sales_data()
    sales_df["order_date"] = pd.to_datetime(sales_df["order_date"])

    model_df = pd.DataFrame(MODEL_SCORES)
    accuracy_fig = px.bar(
        model_df,
        x="model",
        y="accuracy",
        title="Model Accuracy Comparison",
        text="accuracy",
        color="accuracy",
        color_continuous_scale="Viridis",
    )
    accuracy_fig.update_traces(texttemplate="%{text:.2f}")
    accuracy_fig.update_layout(xaxis_title="Model", yaxis_title="Accuracy", xaxis_tickangle=-30)

    metric_long = model_df.melt(
        id_vars="model",
        value_vars=["precision", "recall", "f1"],
        var_name="metric",
        value_name="score",
    )
    metric_fig = px.line(
        metric_long,
        x="model",
        y="score",
        color="metric",
        markers=True,
        title="Precision / Recall / F1 Score by Model",
    )
    metric_fig.update_layout(xaxis_title="Model", yaxis_title="Score", xaxis_tickangle=-30)

    monthly_sales = (
        sales_df.assign(month=sales_df["order_date"].dt.to_period("M").dt.to_timestamp())
        .groupby("month", as_index=False)["revenue"]
        .sum()
    )
    sales_fig = px.area(
        monthly_sales,
        x="month",
        y="revenue",
        title="Monthly Revenue Trend",
    )
    sales_fig.update_layout(xaxis_title="Month", yaxis_title="Revenue")

    category_fig = px.treemap(
        sales_df,
        path=["region", "product_category"],
        values="revenue",
        title="Revenue by Region and Category",
        color="revenue",
        color_continuous_scale="Blues",
    )

    channel_fig = px.pie(
        sales_df,
        names="sales_channel",
        values="revenue",
        title="Revenue Share by Sales Channel",
        hole=0.35,
    )

    summary = {
        "total_revenue": float(sales_df["revenue"].sum()),
        "average_order": float(sales_df["revenue"].mean()),
        "top_region": sales_df.groupby("region")["revenue"].sum().idxmax(),
        "top_category": sales_df.groupby("product_category")["revenue"].sum().idxmax(),
        "total_orders": int(sales_df.shape[0]),
    }

    return render_template(
        "index.html",
        accuracy_plot=json.dumps(accuracy_fig, cls=PlotlyJSONEncoder),
        metric_plot=json.dumps(metric_fig, cls=PlotlyJSONEncoder),
        sales_plot=json.dumps(sales_fig, cls=PlotlyJSONEncoder),
        category_plot=json.dumps(category_fig, cls=PlotlyJSONEncoder),
        channel_plot=json.dumps(channel_fig, cls=PlotlyJSONEncoder),
        summary=summary,
        model_scores=MODEL_SCORES,
    )


if __name__ == "__main__":
    app.run(debug=True)
