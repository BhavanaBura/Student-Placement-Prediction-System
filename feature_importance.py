import pandas as pd
import matplotlib.pyplot as plt
import pickle

data = pd.read_csv(
    "student_placement_synthetic.csv"
)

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

model = pickle.load(
    open("model.pkl", "rb")
)

plt.figure(figsize=(10, 6))

plt.barh(
    X.columns,
    model.feature_importances_
)

plt.title("Feature Importance")
plt.xlabel("Importance Score")
plt.ylabel("Features")

plt.tight_layout()

plt.savefig(
    "feature_importance.png",
    dpi=300
)

print(
    "Feature importance graph saved as feature_importance.png"
)