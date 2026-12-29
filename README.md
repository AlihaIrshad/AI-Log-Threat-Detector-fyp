# AI-Driven Log Analysis & Threat Detection System

An intelligent cybersecurity defense tool built with **Python** and **Machine Learning** to automatically analyze server logs, detect anomalies (such as Brute Force attacks), and visualize security alerts in real-time.

## Key Features
* **Automated Log Generation:** Simulates realistic server traffic with normal user activity and suspicious brute-force login attempts.
* **AI Anomaly Detection:** Uses the **Isolation Forest** algorithm (`scikit-learn`) to identify malicious IP addresses without relying solely on static rules.
* **Interactive SOC Dashboard:** Built with **Streamlit** to display real-time metrics, traffic distribution charts, and high-risk IP tables.

## Tech Stack
* **Language:** Python 3
* **Data Processing:** Pandas
* **Machine Learning:** Scikit-Learn (Isolation Forest)
* **Web Dashboard:** Streamlit

## How to Run Locally
1. Clone the repository:
   ```bash
   git clone https://github.com
   ```
2. Install required libraries:
   ```bash
   pip install pandas scikit-learn streamlit
   ```
3. Generate logs and launch the dashboard:
   ```bash
   python generator.py
   streamlit run app.py
   ```
