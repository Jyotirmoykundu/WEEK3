# Data Visualization and Reporting with Python

**Week 3 Task — Business Analytics Internship**
**Full written report:** submitted separately as `Data_Visualization_and_Reporting.docx`

## Overview

This repository contains the Python code behind a quarterly sales performance report built for a hypothetical business scenario: **Global Retail Co.**, a mid-sized online retailer, needs a visual, story-driven account of its FY2025 sales performance ahead of a leadership review.

Six purpose-built visualizations were generated from a cleaned FY2025 transactions dataset (structurally consistent with the Week 2 data-cleaning pipeline) to answer specific business questions about revenue trends, market concentration, best-selling products, order value distribution, weekly demand patterns, and order-book health.

## Visualizations

| # | Chart | Business Question Answered |
|---|---|---|
| 1 | Monthly Revenue Trend (line) | Is revenue growing, and when does demand peak? |
| 2 | Revenue by Country (bar) | Which markets should we prioritize or invest in? |
| 3 | Top 10 Products by Revenue (bar) | Which products should drive merchandising decisions? |
| 4 | Order Value Distribution (histogram + boxplot) | What does a typical order look like, and how much does it vary? |
| 5 | Weekly Sales Pattern (bar) | Which days need more staffing or promotional focus? |
| 6 | Order Status Breakdown (donut) | How clean is the order book — standard vs. bulk vs. cancelled? |

All six charts are included pre-rendered in [`charts/`](./charts) — see the full report for the business interpretation behind each one.

## Tech Stack

- Python 3.10+
- [pandas](https://pandas.pydata.org/) / [NumPy](https://numpy.org/) — data aggregation
- [Matplotlib](https://matplotlib.org/) / [Seaborn](https://seaborn.pydata.org/) — chart rendering

## Repository Structure

```
data-visualization-reporting/
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── generate_dataset.py   <- generates a synthetic FY2025 cleaned sales dataset
│   └── generate_charts.py    <- builds all 6 report visualizations
├── data/                     <- raw dataset CSV (gitignored — generate locally)
└── charts/                   <- the 6 rendered PNG visualizations used in the report
```

## Getting Started

```bash
git clone https://github.com/<your-username>/data-visualization-reporting.git
cd data-visualization-reporting

python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

## Usage

```bash
# 1. Generate the synthetic FY2025 sales dataset
python src/generate_dataset.py --out data/cleaned_sales.csv --rows 20000

# 2. Generate all six report visualizations
python src/generate_charts.py --data data/cleaned_sales.csv --out charts/
```

Output charts are written to `charts/`:

```
01_monthly_revenue_trend.png
02_revenue_by_country.png
03_top_products.png
04_order_value_distribution.png
05_weekday_pattern.png
06_order_status_breakdown.png
```

## Design Notes

- A consistent color palette (navy / blue / orange / green) is used across all charts so the report reads as one coherent narrative.
- Chart type was matched deliberately to the shape of each question — line for trend, horizontal bar for ranking, histogram+boxplot for distribution/outliers, donut for part-to-whole composition.
- Currency values are formatted with thousands separators and a £ prefix throughout; direct data labels are used where they aid readability without cluttering the chart.

## License

Released under the MIT License — see [LICENSE](./LICENSE).
