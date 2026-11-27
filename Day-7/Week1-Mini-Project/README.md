
# Superstore Sales Analysis (Week 1 Mini Project)

A data analysis project built with Python, Pandas, NumPy, Matplotlib and Seaborn. It loads a real retail sales dataset, cleans it, analyzes it, and turns the findings into charts and plain-English insights.

This is my Day 7 weekly mini project, where I put together everything I learned in Week 1 of my AI/ML internship.

## Project Goal

Find out **what drives sales and profit** in a retail store, and where the business loses money. The main questions:

- Is the business growing, and when are sales strongest?
- Which product groups make money, and which lose it?
- How do discounts affect profit?
- Which states and regions perform well or badly?

## Dataset

- **Name:** Superstore Dataset (a fictional US retail store), from [Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)
- **Size:** 9,994 rows and 21 columns (9,993 rows after cleaning)
- **Period:** 3 January 2014 to 30 December 2017
- **Currency:** the dataset does not state a currency. Because it is a US store, all money values in this README are treated as US dollars ($).
- **What each row is:** one product line in one order, with its sales amount, quantity, discount and profit
- **Main columns:** Order Date, Ship Mode, Segment, Region, State, Category, Sub-Category, Product Name, Sales, Quantity, Discount, Profit

## Tools Used

| Tool | Used for |
|---|---|
| Python | Functions and loops for repeated analysis |
| Pandas | Loading, cleaning, `groupby`, date handling, discount bands |
| NumPy | Mean, median, maximum and percentile of sales |
| Matplotlib and Seaborn | Charts |
| Jupyter Notebook | Running and documenting the analysis |
| Git and GitHub | Version control and publishing |

## Project Structure

```
Week1-Mini-Project/
├── data/
│   ├── Superstore.csv              (original dataset)
│   └── superstore_cleaned.csv      (created by the analysis notebook)
├── notebook/
│   ├── salesAnalysis.ipynb         (load, inspect, clean, analyze)
│   └── visualizations.ipynb        (charts)
├── images/                         (saved charts)
└── README.md
```

## How to Run

1. Install the libraries:
   ```
   pip install pandas numpy matplotlib seaborn jupyter
   ```
2. Put `Superstore.csv` in the `data/` folder.
3. Open `notebook/salesAnalysis.ipynb` and run all cells. This creates `data/superstore_cleaned.csv`.
4. Open `notebook/visualizations.ipynb` and run all cells. This saves the charts in `images/`.

## What I Did

**1. Inspected the data.** Checked the shape, column types, summary statistics, missing values, duplicates and the categories in each text column.

**2. Cleaned the data.**
- No missing values were found (checked with `isnull()`).
- 1 duplicate row was removed. It only showed up after dropping `Row ID`, because `Row ID` made every row look unique.
- `Row ID` was dropped because it is only a counter.
- Order Date and Ship Date were converted from text to real dates.
- Postal Code was converted to text, because it is a label and not a quantity.
- Sanity checks confirmed that all sales and quantities are above 0, discounts are between 0 and 1, and no order ships before it is ordered.
- New columns were created: Order Year, Order Month, Shipping Days, Profit Margin %, and Discount Band.

**3. Analyzed the data.** Used `groupby` with a reusable `summarize()` function to compare sales, profit, orders, discount and profit margin across Category, Segment, Region, Sub-Category and State. Also looked at yearly and monthly trends, top products and customers, discount levels, and shipping times.

**4. Visualized the findings.** Five charts, shown below.

## Key Numbers

| Measure | Value |
|---|---|
| Total sales | $2,296,919.49 |
| Total profit | $286,409.08 |
| Overall profit margin | 12.47% |
| Total orders | 5,009 |
| Total customers | 793 |
| Average order value | $458.56 |
| Average discount | 15.62% |
| Loss-making rows | 1,870 of 9,993 (18.7%) |

**Orders vs rows:** one order can contain several product lines, and each product line is one row. That is why there are 5,009 orders but 9,993 rows. Average order value is total sales divided by the 5,009 distinct orders (not by the number of rows).

## Charts

### 1. Total profit by Sub-Category
![Profit by Sub-Category](images/01_profit_by_subcategory.png)

### 2. Monthly sales, 2014 to 2017
![Monthly Sales](images/02_monthly_sales.png)

### 3. Distribution of sales values
![Sales Histogram](images/03_sales_histogram.png)

### 4. Share of sales by Category
![Sales Share by Category](images/04_sales_share_by_category.png)

### 5. Average profit by discount level
![Profit by Discount](images/05_profit_by_discount.png)

Profit margin by discount level (total profit divided by total sales in each group):

| Discount level | Total sales | Total profit | Profit margin |
|---|---|---|---|
| No discount | 1,087,908 | 320,988 | 29.51% |
| Low (up to 20%) | 846,522 | 100,785 | 11.91% |
| Medium (21-40%) | 233,857 | -35,805 | -15.31% |
| High (above 40%) | 128,632 | -99,559 | -77.40% |

The margin view shows the same pattern as the average profit per row: profit holds up at low discounts and turns negative above 20%.

## Key Findings & Business Insights

| Data Observation | Business Insight |
|---|---|
| **Sales grew 51% and profit 89% between 2014 and 2017.** | The business is growing, with profitability improving faster than sales. |
| **November and December contribute 30% of total sales, while January and February contribute only 6.7%.** | Demand peaks towards year-end, highlighting a recurring seasonal sales pattern. |
| **Furniture generates 32.3% of sales but only 6.4% of profit, with a 2.49% margin.** | High revenue does not guarantee profitability; Furniture needs pricing and cost reviews. |
| **Tables record the highest sub-category loss ($17,725), despite generating $206,966 in sales.** | High-selling products can still lose money, making pricing and discount reviews essential. |
| **Profit margins decline from 29.51% with no discount to -15.31% for medium discounts and -77.40% for high discounts.** | Higher discounts are strongly associated with lower profitability, highlighting the need for better discount management. |
| **Texas generates $170,188 in sales but records a loss of $25,729.** | Regional sales performance should be evaluated alongside profitability, not revenue alone. |
| **Cisco TelePresence System generates $22,638 in sales but records a loss of $1,811.** | Product performance should be measured by profit as well as sales. |
| **The median sale is $54.48, compared with an average of $229.85; the top 10 customers contribute only 6.7% of sales.** | Most sales are relatively small, and revenue is distributed across a broad customer base. |

The full insights, with the evidence behind each one, are in the final section of `notebook/salesAnalysis.ipynb`.

## Limitations

- The data comes from a **fictional store**, so the findings describe this dataset and not a real company.
- The discount findings show that high discounts **go together with** losses. They do not prove that discounts alone cause the losses, because product type also matters (for example, Binders have a 37% average discount and still earn a 14.86% margin).
- The sales histogram only shows sales under 1,000 (95.3% of rows) so the shape stays readable. The mean and median are calculated on all rows.

## What I Learned

- Applied logical consistency checks and data quality validation to ensure reliable analysis.
- Created meaningful features from existing data to uncover additional trends and patterns.
- Identified relationships between variables and formulated relevant analytical questions.
- Selected appropriate chart types to represent data patterns and communicate findings effectively.
- Interpreted analytical results, identified profitability trends, and translated findings into actionable business insights.

## Demo Video

[\[Demo video link here\]](https://drive.google.com/file/d/1w9um_wX9PEowwyL2cQWlSD1_rGN2CDtU/view?usp=sharing)

