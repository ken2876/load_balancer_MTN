import streamlit as st
import requests
import pandas as pd
import time
from datetime import datetime

# Mobile-money transaction servers
servers = ["http://127.0.0.1:8000", "http://127.0.0.1:8001"]

st.set_page_config(page_title="MTN Mobile Money Load Balancer", layout="wide")
st.title("🔄 MTN Mobile Money AI Load Balancer")
st.markdown("**Real-time transaction routing with ML-predicted load distribution**")

# Sidebar info
with st.sidebar:
    st.header("System Status")
    st.info("""
    **Transaction Microservices:**
    - Wallet Service
    - Payment Processor
    - Settlement Engine
    
    **Routing Strategy:** AI-Assisted
    **Pattern Recognition:** Salary Days, Evening Peaks
    """)

# Layout
col1, col2 = st.columns(2)
metrics_placeholder = col1.container()
pred_placeholder = col2.container()

status_placeholder = st.container()

REFRESH_SECONDS = 2

try:
    while True:
        metrics_list = []
        predictions_list = []
        active_txn_total = 0

        for server in servers:
            # Fetch transaction metrics
            try:
                resp = requests.get(f"{server}/metrics", timeout=2)
                metrics = resp.json() if resp.status_code == 200 else {}
                for sid, data in (metrics.items() if isinstance(metrics, dict) else []):
                    active = data.get("active_transactions", 0)
                    active_txn_total += active
                    metrics_list.append({
                        "Microservice": sid,
                        "Transactions": data.get("transactions", 0),
                        "Active": active,
                        "Total Amount": f"UGX {data.get('total_amount', 0):,.0f}",
                        "Avg Amount": f"UGX {data.get('avg_amount', 0):,.0f}" if data.get('avg_amount') else "—"
                    })
            except Exception as e:
                metrics_list.append({
                    "Microservice": server,
                    "Transactions": "—",
                    "Active": "—",
                    "Total Amount": "—",
                    "Avg Amount": "—"
                })

            # Fetch predicted load
            pred = None
            try:
                resp = requests.post(f"{server}/predict", json={"features": []}, timeout=2)
                if resp.status_code == 200:
                    pred = resp.json()
            except Exception:
                pass

            if isinstance(pred, dict):
                server_name = pred.get("server") or server
                predicted_load = pred.get("predicted_load") or 0
                predictions_list.append({"server": server_name, "predicted_load": predicted_load})
            else:
                predictions_list.append({"server": server, "predicted_load": 0})

        # Metrics DataFrame
        metrics_df = pd.DataFrame(metrics_list) if metrics_list else pd.DataFrame({
            "Microservice": servers,
            "Transactions": [0] * len(servers),
            "Active": [0] * len(servers),
            "Total Amount": ["—"] * len(servers),
            "Avg Amount": ["—"] * len(servers)
        })

        # Predictions DataFrame
        pred_df = pd.DataFrame(predictions_list) if predictions_list else pd.DataFrame({
            "server": servers,
            "predicted_load": [0] * len(servers)
        })

        # Display metrics
        with metrics_placeholder:
            st.subheader("📊 Transaction Microservice Metrics")
            st.dataframe(metrics_df, use_container_width=True)

        # Display predictions
        with pred_placeholder:
            st.subheader("🔮 Predicted Transaction Load (Next Minute)")
            try:
                if not pred_df.empty and pred_df["predicted_load"].sum() > 0:
                    chart_data = pred_df.set_index("server")["predicted_load"].astype(float)
                    st.bar_chart(chart_data)
                else:
                    st.info("Awaiting traffic data...")
            except Exception as e:
                st.write(pred_df)

        # Status line
        with status_placeholder:
            now = datetime.now().strftime("%H:%M:%S")
            st.markdown(f"**Last Updated:** {now} | **Active Transactions:** {active_txn_total}")

        time.sleep(REFRESH_SECONDS)

except KeyboardInterrupt:
    st.info("Dashboard stopped.")
