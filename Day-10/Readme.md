# Day 10: Introduction to Machine Learning

Linear Regression on the cleaned restaurant sales data (Day 8).

## Goal
Learn the ML workflow end to end: split data, train a simple model,
predict on unseen data, and evaluate it honestly.

## Files
- ML_Practice.ipynb: full notebook (workflow, baseline, model, evaluation, cross-validation)
- linear_regression_model.pkl: trained Linear Regression model
- prediction_results.csv: test-set predictions (actual, predicted, error)

## Approach
- Target: order_total | Features: price, quantity
- 80/20 train/test split (random_state=42)
- Baseline: DummyRegressor (predicts the mean)
- Model: LinearRegression (scikit-learn 1.5.2)

## Results
| Model | MAE | R² |
|---|---|---|
| Baseline | 13.16 | ~0.00 |
| Linear Regression | 4.44 | 0.864 |

5-fold cross-validation R²: 0.867 (std 0.004), so the result is stable.

## Key learnings
- order_total = price × quantity is not linear, so a straight-line model
  plateaus near R² 0.87 and can predict negative totals for small orders.
- Adding a price × quantity feature raised R² to 1.0, which shows how
  feature engineering helps (this feature is the target's own formula).
- A baseline and cross-validation are needed to judge whether a score means anything.