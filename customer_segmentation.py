"""
Customer Segmentation & Data Cleaning Pipeline
Author: Praveen Kumar Singh
Tools: pandas, numpy, matplotlib
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def load_and_clean_data(csv_path: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path)

    # Standardize column names and strip whitespace
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

    # Remove exact duplicates and drop rows missing core identifiers
    df = df.drop_duplicates().dropna(subset=["customer_id", "total_spend", "order_count"])

    # Ensure numeric types
    df["total_spend"] = pd.to_numeric(df["total_spend"], errors="coerce")
    df["order_count"] = pd.to_numeric(df["order_count"], errors="coerce")
    df = df.dropna(subset=["total_spend", "order_count"])

    # Average order value
    df["avg_order_value"] = np.where(
        df["order_count"] > 0,
        df["total_spend"] / df["order_count"],
        0.0,
    )
    return df


def segment_customers(df: pd.DataFrame) -> pd.DataFrame:
    spend_q75 = df["total_spend"].quantile(0.75)
    freq_median = df["order_count"].median()

    conditions = [
        (df["total_spend"] >= spend_q75) & (df["order_count"] >= freq_median),
        (df["order_count"] >= freq_median),
        (df["total_spend"] >= spend_q75),
    ]
    choices = [
        "High-Value Loyal",
        "Frequent Core",
        "High-Spend Occasional",
    ]
    df["segment"] = np.select(conditions, choices, default="Low-Engagement")
    return df


def summarize_and_plot(df: pd.DataFrame, output_path: str = "segment_summary.png") -> pd.DataFrame:
    summary = (
        df.groupby("segment", as_index=False)
        .agg(
            customers=("customer_id", "nunique"),
            avg_spend=("total_spend", "mean"),
            avg_orders=("order_count", "mean"),
            avg_aov=("avg_order_value", "mean"),
        )
        .sort_values("avg_spend", ascending=False)
    )

    plt.figure(figsize=(8, 4.5))
    plt.bar(summary["segment"], summary["customers"])
    plt.title("Customers by Segment")
    plt.xlabel("Segment")
    plt.ylabel("Customer Count")
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
    return summary


if __name__ == "__main__":
    sample_data = pd.DataFrame({
        "customer_id": ["C001", "C002", "C003", "C004", "C005", "C006"],
        "total_spend": [1200, 4500, 800, 6200, 1500, 3100],
        "order_count": [2, 8, 1, 10, 3, 5],
    })
    sample_path = "sample_customers.csv"
    sample_data.to_csv(sample_path, index=False)

    cleaned = load_and_clean_data(sample_path)
    segmented = segment_customers(cleaned)
    summary = summarize_and_plot(segmented)
    print(summary.to_string(index=False))
