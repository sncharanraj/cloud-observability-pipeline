import streamlit as st
import pandas as pd
from pymongo import MongoClient
import time

st.set_page_config(page_title="Observability Dashboard", layout="wide")

# ----------------------------
# MongoDB Connection
# ----------------------------

client = MongoClient("mongodb://localhost:27017")
db = client["observability"]

logs = list(db.logs.find({}, {"_id": 0}))
metrics = list(db.metrics.find({}, {"_id": 0}))

logs_df = pd.DataFrame(logs)
metrics_df = pd.DataFrame(metrics)

st.title("📊 Cloud Observability Dashboard")

# ----------------------------
# Tabs
# ----------------------------

tab1, tab2, tab3, tab4 = st.tabs(["Overview", "Metrics", "Logs", "About"])

# ----------------------------
# Auto Refresh Controls
# ----------------------------

st.sidebar.subheader("🔄 Refresh Controls")

auto_refresh = st.sidebar.checkbox("Enable auto-refresh", value=False)
refresh_interval = st.sidebar.slider("Refresh interval (seconds)", 5, 60, 10)

if st.sidebar.button("Refresh now"):
    st.rerun()

if auto_refresh:
    time.sleep(refresh_interval)
    st.rerun()

# ----------------------------
# Overview Tab
# ----------------------------

with tab1:
    st.subheader("📊 Overview")

    if not metrics_df.empty:
        metrics_df["timestamp"] = pd.to_datetime(metrics_df["timestamp"])

        col1, col2, col3 = st.columns(3)
        col1.metric("CPU (latest %)", metrics_df["cpu"].iloc[-1])
        col2.metric("Memory (latest %)", metrics_df["memory"].iloc[-1])
        col3.metric("Disk (latest %)", metrics_df["disk"].iloc[-1])

        st.write("### Recent CPU Trend")
        st.line_chart(metrics_df.set_index("timestamp")["cpu"].tail(50))
    else:
        st.info("No metrics available.")

    if not logs_df.empty:
        logs_df["timestamp"] = pd.to_datetime(logs_df["timestamp"])
        st.write("### Recent Logs")
        st.dataframe(logs_df.sort_values("timestamp", ascending=False).head(10))
    else:
        st.info("No logs available.")

# ----------------------------
# Metrics Tab
# ----------------------------

with tab2:
    st.subheader("📈 System Metrics Analytics")

    if not metrics_df.empty:

        metrics_df["timestamp"] = pd.to_datetime(metrics_df["timestamp"])

        col1, col2, col3 = st.columns(3)
        col1.metric("Avg CPU (%)", f"{metrics_df['cpu'].mean():.2f}")
        col2.metric("Max Memory (%)", f"{metrics_df['memory'].max():.2f}")
        col3.metric("Max Disk (%)", f"{metrics_df['disk'].max():.2f}")

        st.write("### CPU Trend")
        st.line_chart(metrics_df.set_index("timestamp")["cpu"])

        st.write("### Memory Usage Trend")
        st.line_chart(metrics_df.set_index("timestamp")["memory"])

        st.write("### Disk Usage Trend")
        st.line_chart(metrics_df.set_index("timestamp")["disk"])

        st.write("### Network I/O (Bytes In / Out)")
        st.line_chart(metrics_df.set_index("timestamp")[["network_in", "network_out"]])
    else:
        st.info("Metrics data not available.")

# ----------------------------
# Logs Tab
# ----------------------------

with tab3:
    st.subheader("📜 Logs with Filters")

    if not logs_df.empty:
        logs_df["timestamp"] = pd.to_datetime(logs_df["timestamp"])

        st.sidebar.header("Log Filters")

        services = logs_df["service"].unique().tolist()
        selected_services = st.sidebar.multiselect("Select Services", services, default=services)

        levels = logs_df["level"].unique().tolist()
        selected_levels = st.sidebar.multiselect("Select Log Levels", levels, default=levels)

        time_options = ["Last 5 minutes", "Last 30 minutes", "Last 1 hour", "Last 24 hours", "All"]
        selected_time = st.sidebar.selectbox("Time Range", time_options)

        filtered_logs = logs_df[
            logs_df["service"].isin(selected_services) &
            logs_df["level"].isin(selected_levels)
        ]

        if selected_time != "All":
            now = pd.Timestamp.now(tz="UTC")
            time_map = {
                "Last 5 minutes": now - pd.Timedelta(minutes=5),
                "Last 30 minutes": now - pd.Timedelta(minutes=30),
                "Last 1 hour": now - pd.Timedelta(hours=1),
                "Last 24 hours": now - pd.Timedelta(hours=24),
            }
            filtered_logs = filtered_logs[filtered_logs["timestamp"] >= time_map[selected_time]]

        st.dataframe(filtered_logs.sort_values("timestamp", ascending=False))
    else:
        st.info("No logs data found.")

# ----------------------------
# About Tab
# ----------------------------

with tab4:
    st.subheader("ℹ️ About This Project")
    st.markdown("""
    This observability platform collects logs and system metrics using Python agents,
    stores them in MongoDB, and visualizes them through a custom Streamlit dashboard.

    **Components:**
    - FastAPI backend
    - Metrics Agent (CPU, RAM, Disk, Network)
    - Log Generator (simulated services)
    - MongoDB storage
    - Streamlit dashboard with filters, trends, and live refresh
    """)
