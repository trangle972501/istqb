# Dataset Combinations
"""
    |Model                  |Dataset   |Training   |Validation |Test   |
    |-------------------    |--------- |--------   |---------  |-----  |
    |Logistic Regression    |Dataset A |60%        |20%        |20%    |
    |Decision Tree          |Dataset C |80%        |10%        |10%    |
    |Random Forest          |Dataset A |60%        |20%        |20%    |

    Metrics: Training Time, Accuracy, Precision, Recall, F1-score
"""

import time
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.datasets import load_iris

# ============================================================
# 1. Load dataset
# ============================================================

iris = load_iris()
X = iris.data
y = iris.target

# ============================================================
# 2. Create Dataset A
#    60% Training / 20% Validation / 20% Test
# ============================================================

X_train, X_temp, y_train, y_temp = train_test_split(X, y, test_size=0.4, random_state=42)
X_val, X_test, y_val, y_test = train_test_split(X_temp, y_temp, test_size=0.5, random_state=42)

# ============================================================
# 3. Create Dataset B
#    80% Training / 10% Validation / 10% Test
# ============================================================

X_train_B, X_temp_B, y_train_B, y_temp_B = train_test_split(X, y, test_size=0.2, random_state=42)
X_val_B, X_test_B, y_val_B, y_test_B = train_test_split(X_temp_B, y_temp_B, test_size=0.5, random_state=42)


# ============================================================
# 4. Define models
# ============================================================

models = {
    "Model A - Logistic Regression":
        LogisticRegression(max_iter=200),
    "Model B - Decision Tree":
        DecisionTreeClassifier(random_state=42),
    "Model C - Random Forest":
        RandomForestClassifier(n_estimators=100, random_state=42)
}

# ============================================================
# 5. Define datasets
# ============================================================

datasets = {
    "Dataset A": (X_train, X_val, X_test, y_train, y_val, y_test),
    "Dataset B": (X_train_B, X_val_B, X_test_B, y_train_B, y_val_B, y_test_B)
}

# ============================================================
# 6. Train + Evaluate
# ============================================================
results = []

for model_name, model in models.items():
    for dataset_name, (X_train, X_val, X_test, y_train, y_val, y_test) in datasets.items():
        # Create a fesh model for each experiment
        if model_name == "Model A - Logistic Regression":
            experiment_model = LogisticRegression(max_iter=200)
        elif model_name == "Model B - Decision Tree":
            experiment_model = DecisionTreeClassifier(random_state=42)
        elif model_name == "Model C - Random Forest":
            experiment_model = RandomForestClassifier(n_estimators=100, random_state=42)
        
        # -----------------------------
        # Training
        # -----------------------------
        start_time = time.perf_counter()
        experiment_model.fit(X_train, y_train)
        training_time = time.perf_counter() - start_time

        # -----------------------------
        # Prediction
        # -----------------------------
        y_pred = experiment_model.predict(X_test)

        # -----------------------------
        # Metrics
        # -----------------------------
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
        recall = recall_score(y_test, y_pred, average='weighted', zero_division=0)
        f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)

        # -----------------------------
        # Store result
        # -----------------------------
        results.append({
            "Model": model_name,
            "Dataset": dataset_name,
            "Training Time (s)": training_time,
            "Accuracy": accuracy,
            "Precision": precision,
            "Recall": recall,
            "F1-score": f1
        })
    
# ============================================================
# 7. Create result table
# ============================================================
results_df = pd.DataFrame(results)

# Round numbers for readability
results_df["Training Time (s)"] = results_df["Training Time (s)"].round(4)
results_df["Accuracy"] = results_df["Accuracy"].round(4)
results_df["Precision"] = results_df["Precision"].round(4)
results_df["Recall"] = results_df["Recall"].round(4)
results_df["F1-score"] = results_df["F1-score"].round(4)

# ============================================================
# 8. Print table
# ============================================================
print("\nML Model Comparison:")
print("=" * 100)
print(results_df.to_string(index=False))
        
        
       