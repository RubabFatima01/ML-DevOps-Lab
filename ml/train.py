import json
import os
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score, precision_score, recall_score, confusion_matrix
from sklearn.model_selection import train_test_split

FEATURES = ["test_duration_trend", "author_recent_commits", "files_changed", "lines_added", "prev_failures"]

def load_data():
    if os.path.exists("ml/build_history.json"):
        with open("ml/build_history.json") as f:
            data = json.load(f)
        X = np.array([[d[feat] for feat in FEATURES] for d in data])
        y = np.array([d["failed"] for d in data])
        return X, y
    np.random.seed(42)
    n = 200
    X = np.random.rand(n, len(FEATURES)) * 10
    y = (X[:, 0] + X[:, 1] + np.random.randn(n) * 2 > 10).astype(int)
    return X, y

def metrics(y_true, y_pred):
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred).ravel()
    prec = precision_score(y_true, y_pred, zero_division=0)
    rec = recall_score(y_true, y_pred, zero_division=0)
    far = fp / (fp + tn) if (fp + tn) > 0 else 0
    return prec, rec, far

if __name__ == "__main__":
    X, y = load_data()
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    lr = LogisticRegression(max_iter=1000)
    lr.fit(X_train, y_train)
    lr_proba = lr.predict_proba(X_test)[:, 1]
    lr_pred = lr.predict(X_test)
    print(f"Logistic Regression ROC-AUC: {roc_auc_score(y_test, lr_proba):.4f}")
    print(f"Logistic Regression Precision: {metrics(y_test, lr_pred)[0]:.4f}, Recall: {metrics(y_test, lr_pred)[1]:.4f}, FAR: {metrics(y_test, lr_pred)[2]:.4f}")
    rf = RandomForestClassifier(n_estimators=100, random_state=42)
    rf.fit(X_train, y_train)
    rf_proba = rf.predict_proba(X_test)[:, 1]
    rf_pred = rf.predict(X_test)
    print(f"Random Forest ROC-AUC: {roc_auc_score(y_test, rf_proba):.4f}")
    print(f"Random Forest Precision: {metrics(y_test, rf_pred)[0]:.4f}, Recall: {metrics(y_test, rf_pred)[1]:.4f}, FAR: {metrics(y_test, rf_pred)[2]:.4f}")
    importances = list(zip(FEATURES, rf.feature_importances_))
    importances.sort(key=lambda x: x[1], reverse=True)
    print("Top 3 RandomForest Feature Importances:")
    for name, imp in importances[:3]:
        print(f"{name}: {imp:.4f}")
    import pickle
    with open("ml/model_rf.pkl", "wb") as f:
        pickle.dump(rf, f)
    with open("ml/model_lr.pkl", "wb") as f:
        pickle.dump(lr, f)