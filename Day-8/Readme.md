# Restaurant Sales: Data Cleaning & Preprocessing

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-data%20cleaning-150458?logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-numerical%20computing-013243?logo=numpy)
![Jupyter](https://img.shields.io/badge/Jupyter-notebook-F37626?logo=jupyter)

A hands-on project to practice data cleaning and preprocessing using a restaurant sales dataset. The project focuses on identifying data quality issues, handling missing values, correcting inconsistencies, and preparing data for further analysis and machine learning.

**Day 8 Task:** Data Cleaning & Preprocessing (AI/ML Internship)

---

## 🎯 Project Overview

The main objectives of this project are to:

1. Understand the dataset and identify data quality issues.
2. Handle missing values and inconsistencies.
3. Apply suitable data cleaning techniques.
4. Check data accuracy and consistency.
5. Prepare data for machine learning.
6. Create summary datasets for further analysis.

---

## 📊 Dataset

**Name:** Restaurant Sales: Dirty Data for Cleaning Training

| Property | Value |
|---|---|
| Rows | 17,534 |
| Columns | 9 |
| Date Range | 2022-01-01 to 2023-12-31 |
| Customers | 100 |
| Menu Items | 26 |
| Categories | 5 |

### Columns

| Column | Description |
|---|---|
| `Order ID` | Unique order identifier |
| `Customer ID` | Customer identifier |
| `Category` | Food category |
| `Item` | Ordered item |
| `Price` | Unit price |
| `Quantity` | Number of units ordered |
| `Order Total` | Price × Quantity |
| `Order Date` | Date of order |
| `Payment Method` | Payment type |

> The raw CSV is not included in this repository. See [Getting Started](#-getting-started) to add the dataset.

---

## 🔄 Workflow

1. **Data Understanding** – Explore the dataset, data types, missing values, duplicates and value distributions.
2. **Data Cleaning** – Handle missing values, correct inconsistencies and recover values where possible.
3. **Data Validation** – Check data accuracy and consistency after cleaning.
4. **Data Preparation** – Create date-based features, encode categorical columns and apply scaling.
5. **Data Splitting** – Divide the dataset into training and testing sets.
6. **Data Aggregation** – Generate monthly sales and customer-level summaries.

---

## 🔍 Key Findings

### Missing Values

| Column | Missing Values | Percentage |
|---|---:|---:|
| Item | 1,758 | 10.03% |
| Payment Method | 1,082 | 6.17% |
| Price | 876 | 5.00% |
| Quantity | 430 | 2.45% |
| Order Total | 430 | 2.45% |

### Missing Value Patterns

- 15,252 rows contain complete information.
- Some missing values could be recovered using the menu reference and the relationship between price, quantity and order total.
- 430 rows had no information about the item, price, quantity or order total, making recovery impossible.

### Other Observations

- No duplicate rows or repeated Order IDs were found.
- Missing values were distributed across different categories and years.
- Some item names remained unknown because multiple menu items had the same category and price.

---

## 🛠️ Methodology

### 1. Data Understanding
- Checked dataset shape, column types and summary statistics.
- Identified missing values and their patterns.
- Checked duplicates, unique values and data ranges.

### 2. Data Cleaning
- Standardised column names and text values.
- Converted date columns into datetime format.
- Recovered missing prices using menu information and calculations.
- Recovered item names where a unique match was available.
- Calculated missing quantities and order totals where possible.
- Used `Unknown` for values that could not be reliably identified.

### 3. Handling Unrecoverable Records

430 rows had no usable sales information. Three approaches were considered: dropping the rows, keeping them with a flag, or estimating the missing values.

**Decision:** The rows were dropped because estimating their sales values would introduce artificial revenue into the dataset.

### 4. Data Validation
- Checked missing values in important numerical columns.
- Verified the relationship between price, quantity and order total.
- Checked menu prices, categories and duplicate records.

### 5. Data Preparation

| Technique | Purpose |
|---|---|
| Date Features | Extract year, month, quarter and weekday |
| Cyclical Encoding | Represent month values using sine and cosine |
| One-Hot Encoding | Convert categorical columns into numerical columns |
| Frequency Encoding | Represent item frequency |
| Train-Test Split | Split data into 80% training and 20% testing |
| Standardisation | Scale values using Z-score |
| Min-Max Scaling | Scale values between 0 and 1 |

Scaling was fitted on the training data and then applied to the testing data.

### 6. Data Aggregation
- Monthly revenue by category.
- Customer-level summaries, including total spend and order counts.

---

## 📈 Results

- **430 rows removed:** Records without usable sales information were excluded.
- **17,104 rows retained:** Final cleaned dataset.
- **No missing numerical values:** Price, quantity and order total were successfully populated.
- **Data consistency:** All retained records satisfied the price × quantity = order total relationship.
- **557 unknown items:** Retained because their exact identities could not be determined reliably.
- **Machine learning preparation:** Created a dataset with 22 features and one target column.
- **Train-test split:** 13,683 training records and 3,421 testing records.
- **Aggregation:** Generated monthly revenue summaries and customer-level reports.

---

## 📦 Output Files

| File | Rows × Columns | Description |
|---|---|---|
| `restaurant_sales_cleaned.csv` | 17,104 × 10 | Cleaned dataset |
| `restaurant_sales_preprocessed.csv` | 17,104 × 23 | Prepared dataset for machine learning |
| `restaurant_monthly_revenue.csv` | 24 × 5 | Monthly revenue by category |

---

## 📁 Repository Structure

```text
.
├── Day8_Data_Cleaning.ipynb
├── restaurant_sales_data.csv
├── restaurant_sales_cleaned.csv
├── restaurant_sales_preprocessed.csv
├── restaurant_monthly_revenue.csv
└── README.md
```

---

## 🚀 Getting Started

**1. Clone the repository**

```bash
git clone https://github.com/vaishalijeyaraj/<your-repo-name>.git
cd <your-repo-name>
```

**2. Install dependencies**

```bash
pip install pandas numpy jupyter
```

**3. Add the dataset**

Place `restaurant_sales_data.csv` in the project folder.

**4. Run the notebook**

```bash
jupyter notebook Day8_Data_Cleaning.ipynb
```

Run all cells from top to bottom to perform the cleaning and preprocessing steps and generate the output files.

---

## ⚠️ Limitations & Next Steps

- The dataset is synthetic and may not represent actual restaurant sales patterns.
- Predicting `order_total` using price and quantity would cause target leakage because they are directly related.
- Item frequency should be calculated using training data only to avoid data leakage.
- Next steps include building a reusable preprocessing pipeline and exploring monthly sales forecasting.

---

## 👩‍💻 Author

**Vaishali**

GitHub: [Click here](https://github.com/vaishalijeyaraj)

⭐ If you found this project useful, consider giving the repository a star.