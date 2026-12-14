# Dataset -> Train -> Model -> Accurancy/Recision/Recall/F1-score

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

from sklearn.datasets import load_iris
iris = load_iris()
X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Test Dataset
"""
    y_test: Actual results
    y_pred: Model prediction
    For example:
        | Actual        | Predicted        |    |
        |--------       |-----------       |--  |
        |   Setosa      |     Setosa       | ✓  |
        |   Setosa      |     Setosa       | ✓  |
        |   Versicolor  |     Virginica    | ✗  |
        |   Virginica   |     Virginica    | ✓  |
    Metrics will be calculated based on the comparison of y_test and y_pred
"""
y_pred = model.predict(X_test)

# Accuracy: prediction correct / total predictions
from sklearn.metrics import accuracy_score
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

# Precision: TP / (TP + FP)
"""
Example: Spam email detection
    Model says email is spam (positive) or not spam (negative)
    There are 100 emails that model predicts as spam, but 
        - 90 of them are actually spam.
        - 10 of them are actually not spam.
    Precision = 90 / (90 + 10) = 0.9
"""
from sklearn.metrics import precision_score
precision = precision_score(y_test, y_pred, average='weighted') #Iris has 3 classes, so we use weighted average to account for class imbalance
print("Precision:", precision)

# Recall: TP / (TP + FN)
"""
    Example: Spam email detection
    There are 100 emails that are actually spam
    - Model predicts 90 of them as spam (true positive)
    - Model predicts 10 of them as not spam (false negative)
    Recall = 90 / (90 + 10) = 0.9
"""
from sklearn.metrics import recall_score
recall = recall_score(y_test, y_pred, average='weighted')
print("Recall:", recall)

#F1-score: 2 * (Precision * Recall) / (Precision + Recall)
from sklearn.metrics import f1_score
f1 = f1_score(y_test, y_pred, average='weighted')
print("F1-score:", f1)

# The correct way to perform the exercise
# Instead of calculating each one individually, we can use classification_report to get all metrics at once
from sklearn.metrics import classification_report
class_report = classification_report(y_test, y_pred, target_names=iris.target_names)
print("===== Classification report ======:")
print(class_report)

# Understanding Macro-average and Weighted-average
"""
    Macro-average: Calculate metrics for each class, then take the average (treat all classes equally)
    For example, if we have 3 classes with the following F1-scores:
        - Class 1: 0.9
        - Class 2: 0.8
        - Class 3: 0.7
    Macro-average F1-score = (0.9 + 0.8 + 0.7) / 3 = 0.8

    Weighted-average: Calculate metrics for each class, then take the average weighted by the number of instances in each class (treat classes with more instances as more important)
    For example, if we have 3 classes with the following F1-scores and support (number of instances):
        - Class 1: F1-score = 0.9, Support = 50
        - Class 2: F1-score = 0.8, Support = 30
        - Class 3: F1-score = 0.7, Support = 20
    Weighted-average F1-score = (0.9 * 50 + 0.8 * 30 + 0.7 * 20) / (50 + 30 + 20) = 0.83
    In this case, we use weighted-average because the Iris dataset has 3 classes with different number of instances.
"""