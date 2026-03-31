"""
Sales Performance & Customer Insights — ETL + Aggregation Pipeline
Author: Praveena Ayyappan
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from datetime import datetime, timedelta
import warnings

warnings.filterwarnings("ignore")
sns.set_theme(style="whitegrid")

BASE      = Path(__file__).parent.parent
DATA_RAW  = BASE / "data" / "raw"  / "sales_data.csv"
DATA_PROC = BASE / "data" / "processed" / "sales_cleaned.csv"
FIG_DIR   = BASE / "reports" / "screenshots"

FIG_DIR.mkdir(parents=True, exist_ok=True)


# ─── 1. Generate / Load Data ─────────────────────────────────────────────────
def load_or_generate(n: int = 20_000) -> pd.DataFrame:
    if DATA_RAW.exists():
        df = pd.read_csv(DATA_RAW, parse_dates=["order_date"])
        print(f"[DATA] Loaded {len(df):,} records")
        return df

    print("[INFO] Generating synthetic sales dataset...")
    np.random.seed(42)
    regions    = ["North", "South", "East", "West", "Central"]
    categories = ["Electronics", "Apparel", "Home & Kitchen", "Fitness", "Books"]
    segments   = ["Consumer", "Corporate", "Home Office"]

    start = datetime(2023, 1, 1)
    dates = [start + timedelta(days=int(d)) for d in np.random.randint(0, 365, n)]

    df = pd.DataFrame({
        "order_id":      [f"ORD-{i:06d}" for i in range(n)],
        "order_date":    dates,
        "region":        np.random.choice(regions, n),
        "category":      np.random.choice(categories, n),
        "segment":       np.random.choice(segments, n),
        "quantity":      np.random.randint(1, 10, n),
        "unit_price":    np.round(np.random.uniform(10, 500, n), 2),
        "discount":      np.round(np.random.uniform(0, 0.4, n), 2),
        "cost_ratio":    np.round(np.random.uniform(0.4, 0.75, n), 2),
    })
    df["revenue"]      = df["quantity"] * df["unit_price"] * (1 - df["discount"])
    df["cost"]         = df["revenue"] * df["cost_ratio"]
    df["profit"]       = df["revenue"] - df["cost"]
    df["profit_margin"]= df["profit"] / df["revenue"]
    df["month"]        = df["order_date"].dt.to_period("M").astype(str)

    DATA_RAW.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(DATA_RAW, index=False)
    print(f"[DATA] Generated {len(df):,} records")
    return df


# ─── 2. Data Cleaning ────────────────────────────────────────────────────────
def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates(subset="order_id")
    df = df.dropna(subset=["revenue", "order_date"])
    df["revenue"]  = df["revenue"].clip(lower=0)
    df["profit"]   = df["profit"].clip(lower=-df["revenue"])
    df.to_csv(DATA_PROC, index=False)
    print(f"[CLEAN] {len(df):,} clean records → {DATA_PROC}")
    return df


# ─── 3. KPI Computation ──────────────────────────────────────────────────────
def compute_kpis(df: pd.DataFrame) -> dict:
    total_revenue  = df["revenue"].sum()
    total_profit   = df["profit"].sum()
    avg_margin     = df["profit_margin"].mean()
    unique_orders  = df["order_id"].nunique()

    monthly = df.groupby("month")["revenue"].sum().reset_index()
    monthly["mom_growth"] = monthly["revenue"].pct_change() * 100

    kpis = {
        "total_revenue":   round(total_revenue, 2),
        "total_profit":    round(total_profit, 2),
        "avg_margin_pct":  round(avg_margin * 100, 2),
        "total_orders":    unique_orders,
        "avg_order_value": round(total_revenue / unique_orders, 2),
        "best_month":      monthly.loc[monthly["revenue"].idxmax(), "month"],
        "avg_mom_growth":  round(monthly["mom_growth"].mean(), 2),
    }

    print("\n📊 KPI Summary")
    print("─" * 40)
    for k, v in kpis.items():
        print(f"  {k:<25}: {v}")
    return kpis


# ─── 4. Visualizations ───────────────────────────────────────────────────────
def generate_charts(df: pd.DataFrame) -> None:
    print("\n[CHARTS] Generating visualizations...")

    # Revenue over time
    monthly = df.groupby("month")["revenue"].sum().reset_index()
    plt.figure(figsize=(14, 5))
    plt.plot(monthly["month"], monthly["revenue"] / 1e6, marker="o",
             color="#4F8EF7", linewidth=2.5, markersize=5)
    plt.fill_between(monthly["month"], monthly["revenue"] / 1e6, alpha=0.15, color="#4F8EF7")
    plt.title("Monthly Revenue Trend", fontsize=15, fontweight="bold")
    plt.ylabel("Revenue (₹ Millions)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(FIG_DIR / "revenue_overview.png", dpi=150)
    plt.close()

    # Top 5 categories by revenue
    top_cats = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    plt.figure(figsize=(10, 5))
    sns.barplot(x=top_cats.index, y=top_cats.values / 1e6, palette="viridis")
    plt.title("Revenue by Product Category", fontsize=15, fontweight="bold")
    plt.ylabel("Revenue (₹ Millions)")
    plt.tight_layout()
    plt.savefig(FIG_DIR / "product_performance.png", dpi=150)
    plt.close()

    # Regional performance
    regional = df.groupby("region")[["revenue", "profit"]].sum().reset_index()
    x = np.arange(len(regional))
    w = 0.35
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(x - w/2, regional["revenue"] / 1e6, w, label="Revenue", color="#4F8EF7")
    ax.bar(x + w/2, regional["profit"]  / 1e6, w, label="Profit",  color="#F7844F")
    ax.set_xticks(x)
    ax.set_xticklabels(regional["region"])
    ax.set_title("Regional Revenue vs Profit", fontsize=15, fontweight="bold")
    ax.set_ylabel("Amount (₹ Millions)")
    ax.legend()
    plt.tight_layout()
    plt.savefig(FIG_DIR / "regional_map.png", dpi=150)
    plt.close()

    # Customer segments
    seg_rev = df.groupby("segment")["revenue"].sum()
    plt.figure(figsize=(7, 7))
    plt.pie(seg_rev, labels=seg_rev.index, autopct="%1.1f%%",
            startangle=90, colors=["#4F8EF7", "#F7844F", "#4FC7A3"])
    plt.title("Revenue by Customer Segment", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig(FIG_DIR / "customer_segments.png", dpi=150)
    plt.close()

    print(f"[CHARTS] Saved to {FIG_DIR}")


# ─── Entry Point ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    df   = load_or_generate()
    df   = clean_data(df)
    kpis = compute_kpis(df)
    generate_charts(df)
    print("\n✅ Sales pipeline complete.")
