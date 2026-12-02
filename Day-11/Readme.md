# Day 11: Classification Models

Comparing **Logistic Regression** and a **Decision Tree** on the Breast Cancer dataset (built into scikit-learn). The notebook predicts whether a tumour is malignant or benign.

## Objective
- Understand classification problems
- Train a Logistic Regression model and a Decision Tree model
- Compare both models using accuracy and other metrics
- Record observations

## Dataset
- Source: `sklearn.datasets.load_breast_cancer`
- 569 samples, 30 numeric features, no missing values
- Target: `0` = malignant (37.3%), `1` = benign (62.7%)
- Split: 80% training (455 rows) / 20% testing (114 rows), stratified by class

## Workflow
1. Load and explore the dataset
2. Split into training and testing data (test set locked until the end)
3. Baseline using `DummyClassifier`
4. Logistic Regression using a Pipeline (`StandardScaler` + `LogisticRegression`)
5. Decision Tree with no depth limit (to show overfitting)
6. Tune the tree depth using 5-fold cross-validation
7. Compare all models using the same metrics
8. Compare training and validation performance
9. Select the best model using cross-validation results only
10. Evaluate the selected model once on the untouched test set

## Metrics Used
Accuracy, precision, recall, F1-score, confusion matrix, training vs testing accuracy, and cross-validation mean and standard deviation. Precision, recall and F1 are reported for both classes. Malignant is the key class, because missing a malignant tumour is the costly mistake.

## Results

**Cross-validation on the training data (5 folds)**

| Model | CV accuracy | Malignant recall |
|---|---|---|
| Baseline (most frequent) | 0.626 ± 0.000 | 0.000 |
| Logistic Regression | 0.978 ± 0.010 | 0.965 |
| Decision Tree (depth = 2) | 0.932 ± 0.019 | 0.924 |

**Final test set**

| Model | Train accuracy | Test accuracy | Test malignant recall |
|---|---|---|---|
| Baseline (most frequent) | 0.626 | 0.632 | 0.000 |
| Logistic Regression | 0.989 | 0.982 | 0.976 |
| Decision Tree (depth = 2) | 0.958 | 0.895 | 0.952 |

**Selected model:** Logistic Regression, chosen using cross-validation only. On the test set it caught 41 of 42 malignant tumours, missed 1, and wrongly flagged 1 benign tumour out of 72.

## Key Observations
- The baseline reaches about 63% accuracy by always predicting "benign" but catches no malignant cases, so accuracy alone is misleading.
- An unrestricted Decision Tree reaches 100% training accuracy but only about 91.6% in cross-validation, which is overfitting. Limiting the depth reduces this.
- Depths 2 and 4 scored almost the same in cross-validation, so depth 2 was kept because it is simpler.
- Logistic Regression leads the tree by about 4.6 points in cross-validation, much more than the standard deviations, so the difference is real.
- With only 114 test samples, a few predictions can move accuracy by several points.
- The dataset is clean and small, so scores this high are not typical of real-world data.


## How to Run
```bash
pip install numpy pandas matplotlib scikit-learn jupyter
jupyter notebook Day11_Classification_Models.ipynb
```
Run all cells from top to bottom.

## Tools
Python, pandas, NumPy, matplotlib, scikit-learn