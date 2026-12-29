import pandas as pd
from sklearn.ensemble import IsolationForest

print("Loading server logs for AI analysis...")

# 1. Server logs file ko load karna
df = pd.read_csv("server_logs.csv")

# 2. AI model ko dene ke liye zaroori columns (features) nikalna
features = df[["Status_Code", "Failed_Attempts"]]

# 3. Machine Learning Model (Isolation Forest) tayyar karna
model = IsolationForest(contamination=0.15, random_state=42)

# 4. Model ko train karna aur predictions nikalna (-1 = Attack, 1 = Normal)
df["Prediction"] = model.fit_predict(features)

# 5. Sirf pakde gaye attacks (Anomalies) ko alag karna
threats = df[df["Prediction"] == -1]

print(f"\nTotal Logs Analyzed: {len(df)}")
print(f"Suspicious Threats Detected: {len(threats)}")
print("\n--- Top Detected Cyber Attacks (Brute Force) ---")
print(threats[["Timestamp", "IP_Address", "Status_Code", "Failed_Attempts"]].head(10))

# 6. Detected threats ko ek alag report file mein save karna
threats.to_csv("detected_threats.csv", index=False)
print("\nSuccess! Attack report 'detected_threats.csv' mein save ho gayi hai.")