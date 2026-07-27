"""
eda_analysis.py
------------------
Independent pandas cross-check of the SQL analysis queries in
sql/analysis/, plus the chart images used in docs/findings.md.

Reads directly from data/cleaned/ (the output of data_cleaning.py) and
re-implements the same 5 business questions using a fully separate code
path from the SQL. If this and the SQL ever disagree, that's a bug to
find, not a rounding footnote - see docs/methodology.md, Step 6.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
CLEANED_DIR = BASE_DIR / "data" / "cleaned"
CHART_DIR = BASE_DIR / "outputs" / "charts"
CHART_DIR.mkdir(parents=True, exist_ok=True)

sns.set_style("whitegrid")
PALETTE = ["#1B3B6F", "#2E86AB", "#4FA8C9", "#89C2D9", "#F2A541", "#E8743B", "#C1272D"]
sns.set_palette(PALETTE)
plt.rcParams["figure.dpi"] = 130
plt.rcParams["font.size"] = 10
plt.rcParams["axes.titleweight"] = "bold"
plt.rcParams["axes.titlesize"] = 13

insights: list[str] = []


def note(msg) -> None:
    print(msg)
    insights.append(str(msg))


def load_tables() -> dict[str, pd.DataFrame]:
    tables = {}
    for name in ["dim_date", "dim_retailer", "dim_product", "dim_location", "fact_sales"]:
        path = CLEANED_DIR / f"{name}.csv"
        if not path.exists():
            raise FileNotFoundError(f"{path} not found. Run data_cleaning.py first.")
        tables[name] = pd.read_csv(path)
    tables["dim_date"]["full_date"] = pd.to_datetime(tables["dim_date"]["full_date"])
    return tables


def merged_fact(tables: dict[str, pd.DataFrame]) -> pd.DataFrame:
    # retailer_name already lives directly on fact_sales (see
    # docs/methodology.md, Step 2 - Retailer ID wasn't reliable), so no
    # join to dim_retailer is needed here, same as the SQL side.
    return (
        tables["fact_sales"]
        .merge(tables["dim_date"], on="date_key")
        .merge(tables["dim_product"], on="product_key")
        .merge(tables["dim_location"], on="location_key")
    )


def q1_overall_performance(df: pd.DataFrame) -> None:
    total_revenue = df["total_sales"].sum()
    total_profit = df["operating_profit"].sum()
    margin_pct = total_profit / total_revenue * 100
    note("=== Q1: Overall performance ===")
    note(f"Total revenue: ${total_revenue:,.2f}")
    note(f"Total profit: ${total_profit:,.2f}")
    note(f"Margin: {margin_pct:.2f}%")
    note(f"Distinct retailers: {df['retailer_name'].nunique()}")
    note(f"Distinct regions: {df['region'].nunique()}")
    note(f"Distinct products: {df['product_key'].nunique()}")


def q2_product_performance(df: pd.DataFrame) -> pd.DataFrame:
    agg = df.groupby("product_name").agg(
        units_sold=("units_sold", "sum"),
        revenue=("total_sales", "sum"),
        profit=("operating_profit", "sum"),
    ).reset_index()
    agg["margin_pct"] = (agg["profit"] / agg["revenue"] * 100).round(2)
    agg = agg.sort_values("revenue", ascending=False).reset_index(drop=True)
    note("\n=== Q2: Products by revenue ===")
    note(agg.to_string(index=False))
    return agg


def q3_regional_performance(df: pd.DataFrame) -> pd.DataFrame:
    agg = df.groupby("region").agg(
        revenue=("total_sales", "sum"),
        profit=("operating_profit", "sum"),
    ).reset_index()
    agg["margin_pct"] = (agg["profit"] / agg["revenue"] * 100).round(2)
    agg = agg.sort_values("revenue", ascending=False).reset_index(drop=True)
    note("\n=== Q3: Regional performance ===")
    note(agg.to_string(index=False))
    return agg


def q4_retailer_performance(df: pd.DataFrame) -> pd.DataFrame:
    agg = df.groupby("retailer_name").agg(
        revenue=("total_sales", "sum"),
        profit=("operating_profit", "sum"),
    ).reset_index()
    agg["margin_pct"] = (agg["profit"] / agg["revenue"] * 100).round(2)
    agg = agg.sort_values("revenue", ascending=False).reset_index(drop=True)
    note("\n=== Q4: Retailer performance ===")
    note(agg.to_string(index=False))
    return agg


def q5_sales_method_performance(df: pd.DataFrame) -> pd.DataFrame:
    agg = df.groupby("sales_method").agg(
        units_sold=("units_sold", "sum"),
        revenue=("total_sales", "sum"),
        profit=("operating_profit", "sum"),
    ).reset_index()
    agg["margin_pct"] = (agg["profit"] / agg["revenue"] * 100).round(2)
    agg = agg.sort_values("revenue", ascending=False).reset_index(drop=True)
    note("\n=== Q5: Sales method performance ===")
    note(agg.to_string(index=False))
    return agg


def make_charts(
    df: pd.DataFrame,
    product_perf: pd.DataFrame,
    regional_perf: pd.DataFrame,
    retailer_perf: pd.DataFrame,
    method_perf: pd.DataFrame,
) -> None:
    monthly = df.groupby("year_month").agg(revenue=("total_sales", "sum")) \
                .reset_index().sort_values("year_month")
    fig, ax = plt.subplots(figsize=(11, 4.5))
    ax.plot(monthly["year_month"], monthly["revenue"], marker="o", markersize=3,
            color=PALETTE[0], linewidth=2)
    ax.fill_between(monthly["year_month"], monthly["revenue"], color=PALETTE[0], alpha=0.08)
    ax.set_title("Monthly Revenue Trend")
    ax.set_ylabel("Revenue ($)")
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
    ax.set_xticks(ax.get_xticks()[::2])
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "01_monthly_revenue_trend.png")
    plt.close()

    top5 = product_perf.head(5)
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.barh(top5["product_name"][::-1], top5["revenue"][::-1], color=PALETTE[1])
    ax.set_title("Top 5 Products by Revenue")
    ax.set_xlabel("Revenue ($)")
    ax.xaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))
    plt.tight_layout()
    plt.savefig(CHART_DIR / "02_top5_products.png")
    plt.close()

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    axes[0].bar(regional_perf["region"], regional_perf["revenue"], color=PALETTE[2])
    axes[0].set_title("Revenue by Region")
    axes[0].yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))
    axes[1].bar(regional_perf["region"], regional_perf["margin_pct"], color=PALETTE[4])
    axes[1].set_title("Margin % by Region")
    axes[1].yaxis.set_major_formatter(mtick.PercentFormatter())
    plt.tight_layout()
    plt.savefig(CHART_DIR / "03_regional_performance.png")
    plt.close()

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(retailer_perf["retailer_name"], retailer_perf["revenue"], color=PALETTE[3])
    ax.set_title("Revenue by Retailer")
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "04_retailer_performance.png")
    plt.close()

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.pie(method_perf["revenue"], labels=method_perf["sales_method"], autopct="%1.0f%%",
           colors=PALETTE[:len(method_perf)], startangle=90,
           wedgeprops={"edgecolor": "white", "linewidth": 1.5})
    ax.set_title("Revenue Share by Sales Method")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "05_sales_method_mix.png")
    plt.close()

    note(f"\n5 charts written to {CHART_DIR}")


def main() -> None:
    tables = load_tables()
    df = merged_fact(tables)

    q1_overall_performance(df)
    product_perf = q2_product_performance(df)
    regional_perf = q3_regional_performance(df)
    retailer_perf = q4_retailer_performance(df)
    method_perf = q5_sales_method_performance(df)

    make_charts(df, product_perf, regional_perf, retailer_perf, method_perf)

    out_dir = BASE_DIR / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "insights_summary.txt", "w") as f:
        f.write("\n".join(insights))
    print("\nInsights summary written to outputs/insights_summary.txt")


if __name__ == "__main__":
    main()