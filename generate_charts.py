"""
generate_charts.py

Generates the six labeled visualizations used in the Week 3 "Data
Visualization and Reporting" deliverable, using the cleaned sales dataset
produced by generate_dataset.py.

Usage:
    python src/generate_charts.py --data data/cleaned_sales.csv --out charts/
"""

import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd
import seaborn as sns

# ---- shared style ----
NAVY = "#1F3864"
BLUE = "#2E5C8A"
LIGHTBLUE = "#5B9BD5"
ORANGE = "#C55A11"
GREEN = "#4E8542"
GREY = "#8C8C8C"

sns.set_theme(style="whitegrid", rc={
    "axes.edgecolor": "#CCCCCC",
    "axes.labelcolor": "#333333",
    "text.color": "#333333",
    "xtick.color": "#333333",
    "ytick.color": "#333333",
    "grid.color": "#E5E5E5",
    "font.size": 10.5,
})


def savefig(fig, path):
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"saved {path}")


def chart_monthly_revenue_trend(df, outdir):
    monthly = df.groupby("OrderMonth")["OrderValue"].sum().reset_index()
    fig, ax = plt.subplots(figsize=(8.5, 4.2), dpi=200)
    ax.plot(monthly["OrderMonth"], monthly["OrderValue"], marker="o",
            color=NAVY, linewidth=2.2, markersize=5, zorder=3)
    ax.fill_between(range(len(monthly)), monthly["OrderValue"], color=NAVY, alpha=0.08)
    ax.set_title("Monthly Revenue Trend — FY2025", fontsize=13, fontweight="bold", color=NAVY, pad=12)
    ax.set_xlabel("Month")
    ax.set_ylabel("Revenue (£)")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"£{x:,.0f}"))
    plt.setp(ax.get_xticklabels(), rotation=40, ha="right")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    savefig(fig, os.path.join(outdir, "01_monthly_revenue_trend.png"))


def chart_revenue_by_country(df, outdir):
    by_country = (df.groupby("Country")["OrderValue"].sum()
                    .sort_values(ascending=True))
    fig, ax = plt.subplots(figsize=(8.5, 4.2), dpi=200)
    colors = [BLUE if v != by_country.max() else NAVY for v in by_country]
    bars = ax.barh(by_country.index, by_country.values, color=colors, zorder=3)
    ax.set_title("Revenue by Country", fontsize=13, fontweight="bold", color=NAVY, pad=12)
    ax.set_xlabel("Revenue (£)")
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"£{x:,.0f}"))
    for bar, val in zip(bars, by_country.values):
        ax.text(val + by_country.max() * 0.01, bar.get_y() + bar.get_height() / 2,
                f"£{val:,.0f}", va="center", fontsize=9, color="#333333")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    savefig(fig, os.path.join(outdir, "02_revenue_by_country.png"))


def chart_top_products(df, outdir):
    top = (df.groupby("Description")["OrderValue"].sum()
             .sort_values(ascending=False).head(10).sort_values(ascending=True))
    fig, ax = plt.subplots(figsize=(8.5, 4.6), dpi=200)
    bars = ax.barh(top.index, top.values, color=ORANGE, zorder=3)
    ax.set_title("Top 10 Best-Selling Products by Revenue", fontsize=13, fontweight="bold", color=NAVY, pad=12)
    ax.set_xlabel("Revenue (£)")
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"£{x:,.0f}"))
    for bar, val in zip(bars, top.values):
        ax.text(val + top.max() * 0.01, bar.get_y() + bar.get_height() / 2,
                f"£{val:,.0f}", va="center", fontsize=9, color="#333333")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    savefig(fig, os.path.join(outdir, "03_top_products.png"))


def chart_order_value_distribution(df, outdir):
    valid = df[df["OrderValue"] > 0]["OrderValue"]
    capped = valid[valid < valid.quantile(0.99)]  # trim extreme tail for readability

    fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.0), dpi=200,
                              gridspec_kw={"width_ratios": [2.2, 1]})
    axes[0].hist(capped, bins=40, color=LIGHTBLUE, edgecolor="white", zorder=3)
    axes[0].set_title("Order Value Distribution", fontsize=12.5, fontweight="bold", color=NAVY)
    axes[0].set_xlabel("Order Value (£)")
    axes[0].set_ylabel("Number of Orders")
    axes[0].spines["top"].set_visible(False)
    axes[0].spines["right"].set_visible(False)

    axes[1].boxplot(valid, vert=True, patch_artist=True,
                     boxprops=dict(facecolor=LIGHTBLUE, color=NAVY),
                     medianprops=dict(color=ORANGE, linewidth=2),
                     flierprops=dict(markerfacecolor=ORANGE, marker="o", markersize=3, alpha=0.5))
    axes[1].set_title("Outlier View\n(incl. bulk orders)", fontsize=11, fontweight="bold", color=NAVY)
    axes[1].set_xticks([])
    axes[1].set_ylabel("Order Value (£)")
    axes[1].spines["top"].set_visible(False)
    axes[1].spines["right"].set_visible(False)

    fig.tight_layout()
    savefig(fig, os.path.join(outdir, "04_order_value_distribution.png"))


def chart_weekday_pattern(df, outdir):
    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    by_day = df.groupby("DayOfWeek")["OrderValue"].sum().reindex(order)
    fig, ax = plt.subplots(figsize=(8.5, 4.0), dpi=200)
    colors = [GREEN if d in ("Saturday", "Sunday") else BLUE for d in order]
    bars = ax.bar(by_day.index, by_day.values, color=colors, zorder=3)
    ax.set_title("Weekly Sales Pattern by Day of Week", fontsize=13, fontweight="bold", color=NAVY, pad=12)
    ax.set_ylabel("Revenue (£)")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"£{x:,.0f}"))
    plt.setp(ax.get_xticklabels(), rotation=20, ha="right")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    savefig(fig, os.path.join(outdir, "05_weekday_pattern.png"))


def chart_order_status_breakdown(df, outdir):
    total_lines = len(df)
    cancelled = int(df["is_cancelled"].sum())
    outlier = int((df["is_outlier_qty"] & ~df["is_cancelled"]).sum())
    normal = total_lines - cancelled - outlier

    sizes = [normal, outlier, cancelled]
    labels = ["Standard Orders", "Bulk / Outlier Orders", "Cancelled Orders"]
    colors = [BLUE, ORANGE, "#B23A48"]

    fig, ax = plt.subplots(figsize=(6.2, 6.0), dpi=200)
    total = sum(sizes)
    pct = [100 * s / total for s in sizes]

    def autopct_fmt(p):
        return f"{p:.1f}%" if p >= 4 else ""

    wedges, _, autotexts = ax.pie(
        sizes, colors=colors, startangle=90, pctdistance=0.78,
        autopct=autopct_fmt,
        wedgeprops=dict(width=0.42, edgecolor="white", linewidth=2),
        textprops=dict(color="white", fontsize=10, fontweight="bold"),
    )

    # Callout labels for the small slices (outlier/cancelled) so % don't overlap
    callout_offsets = [(1.5, 1.35), (1.15, 1.55)]
    for (wedge, p, offset) in zip(wedges[1:], pct[1:], callout_offsets):
        ang = (wedge.theta2 + wedge.theta1) / 2.0
        x = np.cos(np.radians(ang))
        y = np.sin(np.radians(ang))
        xt, yt = offset
        ax.annotate(f"{p:.1f}%", xy=(x * 0.78, y * 0.78), xytext=(x * xt, y * yt),
                    ha="center", va="center", fontsize=9.5, fontweight="bold", color="#333333",
                    arrowprops=dict(arrowstyle="-", color="#999999", lw=1))

    ax.set_title("Order Status Breakdown", fontsize=13, fontweight="bold", color=NAVY, pad=45)
    ax.legend(wedges, [f"{l} ({s:,})" for l, s in zip(labels, sizes)],
              loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=1, frameon=False, fontsize=9.5)
    fig.tight_layout()
    savefig(fig, os.path.join(outdir, "06_order_status_breakdown.png"))


def main():
    parser = argparse.ArgumentParser(description="Generate visualizations for the Week 3 report.")
    parser.add_argument("--data", default="data/cleaned_sales.csv")
    parser.add_argument("--out", default="charts/")
    args = parser.parse_args()

    os.makedirs(args.out, exist_ok=True)
    df = pd.read_csv(args.data, parse_dates=["InvoiceDate"])

    chart_monthly_revenue_trend(df, args.out)
    chart_revenue_by_country(df, args.out)
    chart_top_products(df, args.out)
    chart_order_value_distribution(df, args.out)
    chart_weekday_pattern(df, args.out)
    chart_order_status_breakdown(df, args.out)

    print("All charts generated.")


if __name__ == "__main__":
    main()
