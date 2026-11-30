# Restaurant Sales – Exploratory Data Analysis

Exploratory Data Analysis (EDA) of a cleaned restaurant sales dataset containing **17,104 orders** from January 2022 to December 2023. The analysis explores sales patterns, customer activity, product performance, and relationships between variables to understand what the data reveals.

## Dataset

- **17,104 rows** and 10 columns, with each row representing one order of a single item and its quantity.
- Covers 2 years, 100 customers, 5 categories, 26 named items, and 4 payment methods.
- No missing values or duplicate rows remain after Day 8 cleaning.
- `order_total` is calculated as `price × quantity`. Each named item has a fixed price; `Unknown` represents unidentified items with varying prices.

## Analysis

- Reviewed dataset structure, data types, missing values, duplicates, and unknown entries.
- Calculated descriptive statistics and examined outliers.
- Explored sales trends, categories, items, customer activity, and variable relationships.
- Created 5 visualizations based on patterns identified during the analysis.
- Developed 5 business insights, connecting key findings with their business implications, limitations, and potential areas for further investigation.

## Key Findings

- **Category performance:** Main Dishes account for 20.2% of orders but 47.1% of revenue. All top 5 items by revenue belong to this category.
- **Item performance:** Order frequency and revenue rankings differ. Water ranks 3rd in orders but second-lowest in revenue, while Steak ranks 11th in orders and 3rd in revenue.
- **Yearly trend:** Revenue decreased by 4.4% from $174,102 in 2022 to $166,516 in 2023. Revenue was lower in 10 of 12 months, with Main Dishes accounting for approximately 63% of the decline.
- **Monthly change:** October 2023 recorded the largest year-over-year monthly revenue decline at 16.3%, with Starters and Main Dishes showing the largest category declines.
- **Customer and time patterns:** No consistent seasonal pattern was observed. Weekday revenue varied by approximately 6%, and the top 10 customers contributed 11.8% of total revenue.

## Visualizations

**1. Orders vs. revenue by category**

![Orders vs revenue by category](visualizations/01_category_orders_vs_revenue.png)

**2. Top items by revenue**

![Top items by revenue](visualizations/02_top_items_revenue_vs_orders.png)

**3. Monthly revenue per day**

![Revenue per day by month](visualizations/03_monthly_revenue_per_day.png)

**4. Order total distribution**

![Order total distribution](visualizations/04_order_total_distribution.png)

**5. Revenue change by category**

![Revenue change by category](visualizations/05_category_change_2022_2023.png)

## Limitations

- The dataset contains revenue but no cost information, so profitability cannot be assessed.
- Each order contains one item, so combinations of items purchased together cannot be studied.
- Quantity values are almost evenly distributed and show virtually no relationship with price, suggesting the dataset may be synthetic or structured.
- 3.3% of item values and 5.5% of payment methods are labelled `Unknown`. Unknown items do not belong to Main Dishes.
- Only two years of data are available. Seasonality cannot be ruled out, and customer loyalty cannot be assessed without retention data.
- Outliers were retained because their values are consistent with the dataset's prices and quantities.
- The monthly revenue chart uses a labelled y-axis starting at $400, which visually magnifies differences compared with a zero baseline.

## Tools

Python · Pandas · Matplotlib · Seaborn · Jupyter Notebook

## How to Run

The notebook uses the cleaned dataset from Day 8. Keep the following repository structure:

```text
Day-8/
└── restaurant_sales_cleaned.csv
Day-9/
├── EDA.ipynb
├── README.md
└── visualizations/
```

Install the required libraries:

```bash
pip install pandas matplotlib seaborn jupyter
```

Open `EDA.ipynb` and run all cells. The visualizations are saved in the `visualizations/` folder.