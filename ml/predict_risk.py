import pickle
import numpy as np

FEATURES = ["test_duration_trend", "author_recent_commits", "files_changed", "lines_added", "prev_failures"]

def predict_risk(features_dict, model_path="ml/model_rf.pkl"):
    with open(model_path, "rb") as f:
        model = pickle.load(f)
    x = np.array([[features_dict[feat] for feat in FEATURES]])
    proba = model.predict_proba(x)[0][1]
    risk = "HIGH" if proba >= 0.7 else "MEDIUM" if proba >= 0.4 else "LOW"
    return float(proba), risk

if __name__ == "__main__":
    sample = {
        "test_duration_trend": 5.0,
        "author_recent_commits": 3.0,
        "files_changed": 4.0,
        "lines_added": 120.0,
        "prev_failures": 1.0
    }
    proba, risk = predict_risk(sample)
    print(f"Failure Probability: {proba:.4f}")
    print(f"Risk Level: {risk}")