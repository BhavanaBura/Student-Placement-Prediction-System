import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Load Dataset
data = pd.read_csv("student_placement_synthetic.csv")

# Features (ONLY IMPORTANT FEATURES)
X = data[
    [
        "cgpa",
        "coding_skills",
        "dsa_score",
        "aptitude_score",
        "communication_skills",
        "internships",
        "certifications"
    ]
]

# Target
y = data["placement_status"]

# Split Data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Logistic Regression
lr = LogisticRegression(max_iter=2000)
lr.fit(X_train, y_train)

lr_pred = lr.predict(X_test)

print("\nLogistic Regression Accuracy")
print(accuracy_score(y_test, lr_pred))

# Random Forest
rf = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

rf.fit(X_train, y_train)

rf_pred = rf.predict(X_test)

print("\nRandom Forest Accuracy")
print(accuracy_score(y_test, rf_pred))

print("\nConfusion Matrix")
print(confusion_matrix(y_test, rf_pred))

# Save Model
pickle.dump(
    rf,
    open("model.pkl", "wb")
)

print("\nModel Saved Successfully")