# Model Metrics - Task 2

## Dataset
- 200 samples (synthetic fallback, as `ml/build_history.json` not present)
- Split: 70% train / 30% test, random_state=42
- Features: test_duration_trend, author_recent_commits, files_changed, lines_added, prev_failures

## Results

| Model | ROC-AUC | Precision | Recall | FAR |
| --- | --- | --- | --- | --- |
| Logistic Regression | 0.8789 | 0.8667 | 0.7429 | 0.1600 |
| Random Forest | 0.8080 | 0.7568 | 0.8000 | 0.3600 |

## Top 3 Random Forest Feature Importances
1. author_recent_commits: 0.3668
2. test_duration_trend: 0.3312
3. files_changed: 0.1182

## Conclusion
Logistic Regression has higher ROC-AUC and lower FAR, while Random Forest has higher Recall.
Both new features (test_duration_trend, author_recent_commits) are the top-2 most important features.