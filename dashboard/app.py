import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from streamlit_autorefresh import st_autorefresh
from core.recommendation import maintenance_steps

# ==============================
# AUTO REFRESH
# ==============================
st_autorefresh(interval=5000, key="refresh")

# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(
    page_title="Industrial CNC Predictive Maintenance",
    layout="wide"
)

# ==============================
# SCADA STYLE THEME
# ==============================

# ==============================
# TITLE
# ==============================
st.title(" Industrial CNC Predictive Maintenance Dashboard")
st.caption("Real-time Multi-CNC Monitoring System")
st.markdown("###  Machine Type: **FANUC CNC**")

# ==============================
# DATABASE
# ==============================
conn = sqlite3.connect("database/machine.db")
df = pd.read_sql("SELECT * FROM machine_data", conn)

if df.empty:
    st.warning("Waiting for machine data...")
    st.stop()

latest = df.iloc[-1]
risk = latest["probability"] * 100

# ==============================
# KPI SECTION
# ==============================
st.subheader("Current Machine Status")

col1, col2, col3, col4 = st.columns(4)

col1.metric(" Spindle RPM", f"{latest['rpm']:.0f}")
col2.metric("Load %", f"{latest['load']:.1f}%")
col3.metric("Alarm Count", f"{int(latest['alarm_count'])}")
col4.metric("Cycle Time", f"{latest['cycle_time']:.1f}s")

st.metric("🚨 Failure Risk", f"{risk:.1f}%")
st.progress(int(risk))

# ==============================
# RISK INDICATOR
# ==============================
if risk > 70:
    st.markdown('<p class="status-red">🔴 HIGH RISK — Immediate Maintenance Required</p>', unsafe_allow_html=True)
elif risk > 40:
    st.markdown('<p class="status-yellow">🟡 MODERATE RISK — Monitor Machine</p>', unsafe_allow_html=True)
else:
    st.markdown('<p class="status-green">🟢 MACHINE RUNNING NORMALLY</p>', unsafe_allow_html=True)

st.divider()

# ==============================
# TREND ANALYSIS
# ==============================
# Set dark background style
plt.style.use("dark_background")

st.subheader("Sensor Trend Analysis")

c1, c2 = st.columns(2)

with c1:
    fig, ax = plt.subplots()
    ax.plot(df["rpm"], color="#00f5ff", linewidth=2)
    ax.set_title("Spindle RPM", color="white")
    ax.set_facecolor("#111827")
    fig.patch.set_facecolor("#111827")
    st.pyplot(fig)

with c2:
    fig, ax = plt.subplots()
    ax.plot(df["load"], color="#ff9f43", linewidth=2)
    ax.set_title("Machine Load %", color="white")
    ax.set_facecolor("#111827")
    fig.patch.set_facecolor("#111827")
    st.pyplot(fig)

c3, c4 = st.columns(2)

with c3:
    fig, ax = plt.subplots()
    ax.plot(df["alarm_count"], color="#ff4d4d", linewidth=2)
    ax.set_title("Alarm Count", color="white")
    ax.set_facecolor("#111827")
    fig.patch.set_facecolor("#111827")
    st.pyplot(fig)

with c4:
    fig, ax = plt.subplots()
    ax.plot(df["probability"] * 100, color="#00ff88", linewidth=2)
    ax.set_title("Failure Probability %", color="white")
    ax.set_facecolor("#111827")
    fig.patch.set_facecolor("#111827")
    st.pyplot(fig)
# ==============================
# ROOT CAUSE + STEPS
# ==============================
st.subheader("Root Cause & Maintenance Recommendation")

st.info(f"Detected Issue: **{latest['cause']}**")

steps = maintenance_steps(latest["cause"])

for i, step in enumerate(steps, 1):
    st.write(f"✔ Step {i}: {step}")

st.divider()

# ==============================
# ALERT HISTORY
# ==============================
st.subheader("🚨 Alert History")

alerts = pd.read_sql(
    "SELECT * FROM alerts ORDER BY timestamp DESC LIMIT 10",
    conn
)

if not alerts.empty:
    st.dataframe(alerts)
else:
    st.success("No recent alerts")

conn.close()