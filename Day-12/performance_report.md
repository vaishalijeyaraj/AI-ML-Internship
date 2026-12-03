# Model Evaluation: Performance Report (Day 12)

## Setup
- Model: Logistic Regression (saved in Day 11, loaded here without retraining)
- Dataset: Breast Cancer Wisconsin (scikit-learn built-in); 80/20 stratified split, random_state=42
- Test set: 114 patients. Malignant (0) is the positive class.

## Results (test set)
| Metric | Score |
|---|---|
| Accuracy | 0.982 |
| Precision (malignant) | 0.976 |
| Recall (malignant) | 0.976 |
| F1 (malignant) | 0.976 |

## Confusion Matrix
| | Predicted malignant | Predicted benign |
|---|---|---|
| Actually malignant | 41 (TP) | 1 (FN) |
| Actually benign | 1 (FP) | 71 (TN) |

The model caught 41 of 42 malignant tumours, missed 1, and raised 1 false alarm(s) among 72 benign patients.

## Most useful metric: Recall (malignant)
A missed cancer (false negative) is far more harmful than a false alarm, and recall is the metric that measures missed cancers. Accuracy alone can look good on imbalanced data even when cancers are missed.

## Limitation
The test set has only 114 samples, so one extra mistake moves the scores by several points.
