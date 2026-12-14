"""
Classification example:
   Build a model to predict the Iris flower species based on four features.
        1. sepal length
        2. sepal width
        3. petal length
        4. petal width
    Output:
        Setosa
        Versicolor
        Virginica
"""

# Load dataset: sklearn includes the Iris dataset, so we don't need to find out it ourselves 
from sklearn.datasets import load_iris
iris = load_iris()

X = iris.data #input/features
y = iris.target #output/labels 

# Split dataset into training, validation and testing sets
"""
For example:
    Training set: 70% of the dataset
    Validation set: 15% of the dataset
    Testing set: 15% of the dataset
"""

from sklearn.model_selection import train_test_split

# 70% training, 30% temporary data
X_train, X_temp, y_train, y_temp = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

# Split temporary data into validation and test
X_val, X_test, y_val, y_test = train_test_split(
    X_temp,
    y_temp,
    test_size=0.50,
    random_state=42,
    stratify=y_temp
)
# Now we have:
"""
    X_train / y_train -> TRAIN MODEL
    X_val / y_val -> VALIDATE MODEL
    X_test / y_test -> TEST MODEL
"""

# Choose ML algorithm: Select a classification model
# RandomForestClassifier is a classification algorithm
from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train the model
model.fit(X_train, y_train)

# Evaluate on Validation Dataset
from sklearn.metrics import accuracy_score

y_val_pred = model.predict(X_val)
val_accuracy = accuracy_score(
    y_val,
    y_val_pred
)
print("Validation accuracy:", val_accuracy)

# Tuning model
for n in [10, 50, 100, 200]:
    model = RandomForestClassifier(
        n_estimators=n,
        random_state=42
    )

    model.fit(X_train, y_train)
    y_val_pred = model.predict(X_val)
    accuracy = accuracy_score(
        y_val,
        y_val_pred
    )
    print(
        f"n_estimators={n}, "
        f"validation accuracy={accuracy:.2f}"
    )

# Final test
# Train the last model
final_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

final_model.fit(X_train, y_train)

# Then 
y_test_pred = final_model.predict(X_test)

test_accuracy = accuracy_score(
    y_test,
    y_test_pred
)

print("Test accuracy:", test_accuracy)

# Confusion matrix
from sklearn.metrics import confusion_matrix
conf_matrix = confusion_matrix(
    y_test,
    y_test_pred
)
print("Confusion matrix:")
print(conf_matrix)

# Precision/Recall/F1-score
from sklearn.metrics import classification_report
class_report = classification_report(
    y_test,
    y_test_pred,
    target_names=iris.target_names
)
print("Classification report:")
print(class_report)