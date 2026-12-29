import streamlit as st
import pandas as pd
from sklearn.ensemble import IsolationForest

# Page ki basic setting aur Title
st.set_page_config(page_title="AI Cyber Threat Detector", layout="wide")
st.title("🛡️ AI-Driven Log Analysis & Threat Detection System")
st.markdown("Real-time server log monitoring using **Isolation Forest (Machine Learning)**.")

# 1. Server logs load karna
try:
    df = pd.read_csv("server_logs.csv")
except FileNotFoundError:
    st.error("Pehle 'generator.py' chala kar server_logs.csv file banayein!")
    st.stop()

# 2. AI Model lagana
features = df[["Status_Code", "Failed_Attempts"]]
model = IsolationForest(contamination=0.15, random_state=42)
df["Prediction"] = model.fit_predict(features)

threats = df[df["Prediction"] == -1]
normal = df[df["Prediction"] == 1]

# 3. Top Summary Cards (Metrics)
col1, col2, col3 = st.columns(3)
col1.metric("Total Logs Scanned", len(df))
col2.metric("Normal Traffic", len(normal))
col3.metric("🚨 Threats Detected", len(threats))

st.divider()

# 4. Visual Charts (Graphs)
st.subheader("📊 Traffic & Attack Overview")
chart_data = pd.DataFrame({
    "Traffic Type": ["Normal Activity", "Cyber Attacks (Threats)"],
    "Count": [len(normal), len(threats)]
})
st.bar_chart(chart_data.set_index("Traffic Type"))

# 5. Suspicious IP Addresses ki Table
st.subheader("🚨 Detected Cyber Attacks (High-Risk IPs)")
if len(threats) > 0:
    st.dataframe(threats[["Timestamp", "IP_Address", "Method", "Status_Code", "Failed_Attempts"]], use_container_width=True)
else:
    st.success("Koi khatarnak attack nahi mila!")