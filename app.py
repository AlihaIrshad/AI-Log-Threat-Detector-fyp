import streamlit as st
import pandas as pd
from sklearn.ensemble import IsolationForest

st.set_page_config(page_title="AI Cyber Threat Detector", layout="wide")
st.title("AI-Driven Log Analysis & Threat Detection System")
st.markdown("Automated server log monitoring using **Isolation Forest** anomaly detection.")

st.sidebar.header("Upload Custom Logs")
uploaded_file = st.sidebar.file_uploader("Upload Server Log CSV", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.sidebar.success("Custom log file loaded.")
else:
    try:
        df = pd.read_csv("server_logs.csv")
        st.sidebar.info("Using default simulated logs (server_logs.csv).")
    except FileNotFoundError:
        st.error("No log file found. Please upload a CSV or run generator.py first.")
        st.stop()

required_cols = ["Status_Code", "Failed_Attempts"]
if not all(col in df.columns for col in required_cols):
    st.error(f"CSV must contain these columns: {required_cols}")
    st.stop()

# Anomaly detection pipeline
features = df[["Status_Code", "Failed_Attempts"]]
model = IsolationForest(contamination=0.15, random_state=42)
df["Prediction"] = model.fit_predict(features)

threats = df[df["Prediction"] == -1]
normal = df[df["Prediction"] == 1]

col1, col2, col3 = st.columns(3)
col1.metric("Total Logs Scanned", len(df))
col2.metric("Normal Traffic", len(normal))
col3.metric("Threats Detected", len(threats))

st.divider()

st.subheader("Traffic & Attack Overview")
chart_data = pd.DataFrame({
    "Traffic Type": ["Normal Activity", "Cyber Attacks (Threats)"],
    "Count": [len(normal), len(threats)]
})
st.bar_chart(chart_data.set_index("Traffic Type"))

st.subheader("Detected Cyber Attacks (High-Risk IPs)")
if len(threats) > 0:
    st.dataframe(threats, use_container_width=True)
    
    # Download button for detected threats
    csv_report = threats.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Threat Report (CSV)",
        data=csv_report,
        file_name="threat_report.csv",
        mime="text/csv"
    )
else:
    st.success("No suspicious activity detected.")
