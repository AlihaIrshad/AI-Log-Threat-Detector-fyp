import pandas as pd
from sklearn.ensemble import IsolationForest

df = pd.read_csv("server_logs.csv")
features = df[["Status_Code", "Failed_Attempts"]]

# Train Isolation Forest model for anomaly detection
model = IsolationForest(contamination=0.15, random_state=42)
df["Prediction"] = model.fit_predict(features)

threats = df[df["Prediction"] == -1]

print(f"Total Logs Analyzed: {len(df)}")
print(f"Suspicious Threats Detected: {len(threats)}")
print(threats[["Timestamp", "IP_Address", "Status_Code", "Failed_Attempts"]].head(10))

threats.to_csv("detected_threats.csv", index=False)
