import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load Kaggle dataset
df = pd.read_csv("Placement_Data_Full_Class.csv")

# Select simple input columns
cols = ["ssc_p", "hsc_p", "degree_p", "workex", "etest_p", "mba_p"]
df = df[cols + ["status"]].dropna()
df["workex"] = df["workex"].map({"Yes": 1, "No": 0})

X = df[cols]
y = df["status"].map({"Not Placed": 0, "Placed": 1})

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=0, stratify=y
)

model = RandomForestClassifier(random_state=0)
model.fit(X_train, y_train)

print("Accuracy:", accuracy_score(y_test, model.predict(X_test)))
joblib.dump(model, "placement_model.joblib")
print("Model saved as placement_model.joblib")
