import streamlit as st
import pandas as pd
from sklearn.ensemble import IsolationForest

# Page ki basic setting aur Title
st.set_page_config(page_title="AI Cyber Threat Detector", layout="wide")
st.title("🛡️ AI-Driven Log Analysis & Threat Detection System")
st.markdown("Real-time server log monitoring using **Isolation Forest (Machine Learning)**.")

# 1. File Uploader Button (Naya Feature)
st.sidebar.header("📂 Upload Custom Logs")
uploaded_file = st.sidebar.file_uploader("Upload any Server Log CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.sidebar.success("Custom log file uploaded successfully!")
else:
    try:
        df = pd.read_csv("server_logs.csv")
        st.sidebar.info("Showing default simulated logs (server_logs.csv).")
    except FileNotFoundError:
        st.error("Pehle 'generator.py' chala kar server_logs.csv banayein ya sidebar se koi CSV upload karein!")
        st.stop()

# Zaroori columns check karna
required_cols = ["Status_Code", "Failed_Attempts"]
if not all(col in df.columns for col in required_cols):
    st.error(f"Uploaded CSV file mein yeh columns hona zaroori hain: {required_cols}")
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
    st.dataframe(threats, use_container_width=True)
else:
    st.success("Koi khatarnak attack nahi mila!")