import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load cleaned data
file_path = Path(__file__).parent.parent / "data" / "cleaned" / "adidas_us_sales.csv"
df = pd.read_csv(file_path)

BACKGROUND_COLOR = "#0d1117"
PANEL_COLOR = "#161b22"
TEXT_COLOR = "#e6edf3"
GRID_COLOR = "#30363d"
ACCENT_COLOR = "#58a6ff"

plt.rcParams.update({
    "figure.facecolor": BACKGROUND_COLOR,
    "axes.facecolor": PANEL_COLOR,
    "savefig.facecolor": BACKGROUND_COLOR,
    "text.color": TEXT_COLOR,
    "axes.labelcolor": TEXT_COLOR,
    "axes.titlecolor": TEXT_COLOR,
    "axes.edgecolor": GRID_COLOR,
    "xtick.color": TEXT_COLOR,
    "ytick.color": TEXT_COLOR,
    "grid.color": GRID_COLOR,
    "axes.grid": True,
    "axes.axisbelow": True,
})

# Re-calculate sales and profit
df["total_sales"] = df["price_per_unit"] * df["units_sold"]
df["operating_profit"] = df["total_sales"] * df["operating_margin"]
df["invoice_date"] = pd.to_datetime(df["invoice_date"])

# Make sure the output folder exists
charts_dir = Path(__file__).parent.parent / "outputs" / "charts"
charts_dir.mkdir(parents=True, exist_ok=True)

# Chart 1: revenue by product (bar chart)
revenue_by_product = df.groupby("product")["total_sales"].sum().sort_values(ascending=False)
revenue_by_product.plot(kind="bar", title="Revenue by Product", color=ACCENT_COLOR)
plt.ylabel("Total Sales ($)")
plt.tight_layout()
plt.savefig(charts_dir / "revenue_by_product.png")
plt.close()

# Chart 2: monthly revenue trend (line chart)
monthly_revenue = df.groupby(df["invoice_date"].dt.to_period("M"))["total_sales"].sum()
monthly_revenue.plot(kind="line", title="Monthly Revenue Trend", color=ACCENT_COLOR)
plt.ylabel("Total Sales ($)")
plt.tight_layout()
plt.savefig(charts_dir / "monthly_revenue_trend.png")
plt.close()

# Chart 3: revenue by sales method (bar chart)
revenue_by_method = df.groupby("sales_method")["total_sales"].sum().sort_values(ascending=False)
revenue_by_method.plot(kind="bar", title="Revenue by Sales Method")
plt.ylabel("Total Sales ($)")
plt.tight_layout()
plt.savefig(charts_dir / "revenue_by_method.png")
plt.close()

print("Charts saved to the charts/ folder.")