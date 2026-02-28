import sqlite3
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

conn = sqlite3.connect("cloud.db")
df = pd.read_sql_query("SELECT cpu, memory, network, state FROM server_metrics", conn)
conn.close()

# Encoder la variable cible
df["state"] = df["state"].map({
    "ACTIVE": 0,
    "DEGRADED": 1,
    "FAILED": 2
})

X = df[["cpu", "memory", "network"]]
y = df["state"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))

joblib.dump(model, "cloud_model.pkl")

print("Model saved successfully!")