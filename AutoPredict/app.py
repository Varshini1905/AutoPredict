import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import time

from data.vehicle_stream import generate_telematics, get_historical_data
from agents.health_agent import predict_health, get_anomaly_score
from agents.voice_agent import generate_voice_message, get_conversation_history
from agents.scheduler_agent import auto_schedule
from agents.rca_agent import analyze_root_cause
from agents.ueba_agent import check_security_anomaly

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AutoPredict – Hero MotoCorp", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        margin: 10px 0;
    }
    .critical-alert {
        background: #ff4444;
        padding: 15px;
        border-radius: 8px;
        color: white;
        font-weight: bold;
    }
    .healthy-status {
        background: #00C851;
        padding: 15px;
        border-radius: 8px;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if 'fleet_data' not in st.session_state:
    st.session_state.fleet_data = None
if 'last_update' not in st.session_state:
    st.session_state.last_update = datetime.now()
if 'alert_history' not in st.session_state:
    st.session_state.alert_history = []

# ---------------- SIDEBAR ----------------
st.sidebar.title("🚗 AutoPredict")
st.sidebar.caption("Hero MotoCorp | Agentic AI Platform")
st.sidebar.markdown("---")

role = st.sidebar.selectbox(
    "🎭 Select Role",
    ["Admin (Master Agent)", "Service Center", "Customer", "Manufacturing Team"]
)

page = st.sidebar.radio(
    "📍 Navigation",
    [
        "🏠 Fleet Overview",
        "📡 Live Telematics",
        "🧪 Health Prediction",
        "📞 Voice Agent",
        "🛠️ Service Scheduler",
        "🔍 RCA/CAPA Analysis",
        "🔒 UEBA Security",
        "📊 Analytics Dashboard"
    ]
)

st.sidebar.divider()

# Auto-refresh toggle
auto_refresh = st.sidebar.checkbox("🔄 Auto-refresh (5s)", value=True)
if auto_refresh:
    st.sidebar.info(f"Last update: {st.session_state.last_update.strftime('%H:%M:%S')}")

st.sidebar.divider()
st.sidebar.info(
    "**Production Note:**\n"
    "Simulated data represents live ECU/telematics feeds "
    "from Hero connected vehicles with ML-based predictions."
)

# ---------------- HEADER ----------------
col1, col2 = st.columns([3, 1])
with col1:
    st.title("🚗 AutoPredict – Master Command Center")
    st.caption("Predict • Notify • Schedule – Autonomous Vehicle Maintenance for Hero MotoCorp")
with col2:
    if st.button("🔄 Refresh Data", type="primary"):
        st.session_state.fleet_data = None
        st.rerun()

# ---------------- VEHICLE IDS ----------------
vehicle_ids = [
    "HERO_SPL_1001",
    "HERO_XTR_2045",
    "HERO_HF_3321",
    "HERO_EV_9007",
    "HERO_GLM_7782"
]

# ---------------- DATA PIPELINE ----------------
@st.cache_data(ttl=5)
def generate_fleet_data():
    fleet_data = []
    
    for vid in vehicle_ids:
        telematics = generate_telematics(vid)
        risk, issue, status, rul, confidence = predict_health(telematics)
        anomaly = get_anomaly_score(telematics)
        schedule = auto_schedule(vid, risk)
        rca = analyze_root_cause(vid, issue, risk) if risk > 55 else None
        security_check = check_security_anomaly(vid, risk)
        
        fleet_data.append({
            "Vehicle ID": vid,
            "Health Status": status,
            "Predicted Issue": issue,
            "Risk (%)": risk,
            "Confidence": confidence,
            "RUL": rul,
            "Anomaly Score": anomaly,
            "Last AI Action": schedule["status"],
            "Telematics": telematics,
            "Schedule": schedule,
            "RCA": rca,
            "Security": security_check,
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        
        # Track critical alerts
        if risk > 70:
            st.session_state.alert_history.append({
                "time": datetime.now(),
                "vehicle": vid,
                "issue": issue,
                "risk": risk
            })
    
    return pd.DataFrame(fleet_data)

# Generate or retrieve data
if st.session_state.fleet_data is None or auto_refresh:
    df = generate_fleet_data()
    st.session_state.fleet_data = df
    st.session_state.last_update = datetime.now()
else:
    df = st.session_state.fleet_data

# Role filtering
if role == "Customer":
    df = df.iloc[:1].copy()
elif role == "Manufacturing Team":
    df = df[df["Risk (%)"] > 55].copy()

# ---------------- PAGES ----------------
if page == "🏠 Fleet Overview":
    st.subheader("🧠 Master Agent – Fleet Overview")
    
    # KPI Metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        critical_count = len(df[df["Risk (%)"] > 70])
        st.metric("🚨 Critical Vehicles", critical_count, 
                 delta=f"{critical_count} need attention", delta_color="inverse")
    with col2:
        avg_risk = df["Risk (%)"].mean()
        st.metric("📊 Avg Fleet Risk", f"{avg_risk:.1f}%", 
                 delta=f"{avg_risk-50:.1f}% from baseline")
    with col3:
        scheduled = len(df[df["Last AI Action"] == "Auto-booked"])
        st.metric("📅 Auto-Scheduled", scheduled, 
                 delta=f"{scheduled} appointments")
    with col4:
        healthy = len(df[df["Health Status"] == "Healthy"])
        st.metric("✅ Healthy Vehicles", healthy, 
                 delta=f"{(healthy/len(df)*100):.0f}% of fleet")
    
    st.markdown("---")
    
    # Fleet table with color coding
    def color_risk(val):
        if val > 70:
            return 'background-color: #ff4444; color: white'
        elif val > 55:
            return 'background-color: #ffaa00; color: white'
        else:
            return 'background-color: #00C851; color: white'
    
    styled_df = df[["Vehicle ID", "Health Status", "Predicted Issue", 
                     "Risk (%)", "Confidence", "RUL", "Last AI Action"]].style.applymap(
        color_risk, subset=['Risk (%)']
    )
    
    st.dataframe(styled_df, use_container_width=True, hide_index=True)
    
    # Risk distribution chart
    st.subheader("📈 Risk Distribution")
    fig = px.bar(df, x="Vehicle ID", y="Risk (%)", 
                 color="Health Status",
                 color_discrete_map={
                     "Critical": "#ff4444",
                     "Warning": "#ffaa00", 
                     "Healthy": "#00C851"
                 })
    st.plotly_chart(fig, use_container_width=True)

elif page == "📡 Live Telematics":
    st.subheader("📡 Live Vehicle Telematics Stream")
    
    selected_vehicle = st.selectbox("Select Vehicle", df["Vehicle ID"].tolist())
    vehicle_data = df[df["Vehicle ID"] == selected_vehicle].iloc[0]
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.json(vehicle_data["Telematics"])
        
        # Historical trend
        st.subheader("📊 Historical Trend (Last 24 Hours)")
        historical = get_historical_data(selected_vehicle)
        
        # Extract data from list of dictionaries
        times = [h['time'] for h in historical]
        temps = [h['engine_temp'] for h in historical]
        vibs = [h['vibration'] for h in historical]
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=times, y=temps,
                                mode='lines+markers', name='Engine Temp (°C)'))
        fig.add_trace(go.Scatter(x=times, y=[v*50 for v in vibs],
                                mode='lines+markers', name='Vibration (x50)'))
        fig.update_layout(
            xaxis_title="Time",
            yaxis_title="Value",
            hovermode='x unified'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.metric("Engine Temp", f"{vehicle_data['Telematics']['engine_temp']}°C")
        st.metric("Vibration", f"{vehicle_data['Telematics']['vibration']} g")
        st.metric("Speed", f"{vehicle_data['Telematics']['speed']} km/h")
        st.metric("Fault Code", vehicle_data['Telematics']['fault_code'])
        
        if vehicle_data['Telematics']['fault_code'] == 1:
            st.error("⚠️ Active Fault Detected!")

elif page == "🧪 Health Prediction":
    st.subheader("🧪 Health Monitoring Agent (AI-Powered)")
    
    cols = st.columns(3)
    for idx, (_, row) in enumerate(df.iterrows()):
        with cols[idx % 3]:
            st.markdown(f"""
            <div class="{'critical-alert' if row['Risk (%)'] > 70 else 'healthy-status'}">
                <h4>{row['Vehicle ID']}</h4>
                <h2>{row['Risk (%)']}%</h2>
                <p>{row['Predicted Issue']}</p>
                <p>Confidence: {row['Confidence']}%</p>
                <p>RUL: {row['RUL']}</p>
                <p>Anomaly: {row['Anomaly Score']:.2f}</p>
            </div>
            """, unsafe_allow_html=True)

elif page == "📞 Voice Agent":
    st.subheader("📞 Voice Agent – Proactive Customer Engagement")
    
    critical = df[df["Risk (%)"] > 55].sort_values("Risk (%)", ascending=False)
    
    if not critical.empty:
        for _, row in critical.iterrows():
            message = generate_voice_message(
                row["Vehicle ID"],
                row["Predicted Issue"],
                row["Risk (%)"]
            )
            
            if row["Risk (%)"] > 70:
                st.error(f"🚨 **CRITICAL ALERT**\n\n{message}")
            else:
                st.warning(f"⚠️ **PREVENTIVE NOTICE**\n\n{message}")
            
            # Simulated conversation
            with st.expander(f"💬 View Conversation History - {row['Vehicle ID']}"):
                history = get_conversation_history(row["Vehicle ID"])
                for msg in history:
                    st.text(msg)
    else:
        st.success("✅ No critical alerts at this moment. All vehicles operating normally!")

elif page == "🛠️ Service Scheduler":
    st.subheader("🛠️ Autonomous Service Scheduling")
    
    scheduled_count = 0
    for _, row in df.iterrows():
        sched = row["Schedule"]
        if sched["status"] == "Auto-booked":
            scheduled_count += 1
            st.warning(
                f"✅ **{row['Vehicle ID']}** → {sched['service_center']}\n\n"
                f"📅 {sched['date']} @ {sched['time']}\n\n"
                f"⚠️ Issue: {row['Predicted Issue']} (Risk: {row['Risk (%)']}%)"
            )
        else:
            st.success(f"✅ **{row['Vehicle ID']}** → No immediate service required")
    
    if scheduled_count > 0:
        st.info(f"📊 Total appointments auto-scheduled: **{scheduled_count}**")

elif page == "🔍 RCA/CAPA Analysis":
    st.subheader("🔍 Root Cause Analysis & Corrective Actions")
    
    rca_data = df[df["RCA"].notna()]
    
    if not rca_data.empty:
        for _, row in rca_data.iterrows():
            with st.expander(f"🔧 {row['Vehicle ID']} - {row['Predicted Issue']}"):
                rca = row["RCA"]
                st.markdown(f"**Root Cause:** {rca['root_cause']}")
                st.markdown(f"**Affected Component:** {rca['component']}")
                st.markdown(f"**Failure Pattern:** {rca['pattern']}")
                st.markdown(f"**Recommended Action:** {rca['action']}")
                st.markdown(f"**Manufacturing Feedback:** {rca['manufacturing_insight']}")
    else:
        st.info("No issues requiring RCA analysis at this time.")

elif page == "🔒 UEBA Security":
    st.subheader("🔒 User & Entity Behavior Analytics")
    
    st.markdown("**AI Agent Security Monitoring**")
    
    for _, row in df.iterrows():
        security = row["Security"]
        if security["anomaly_detected"]:
            st.error(
                f"⚠️ **Security Alert: {row['Vehicle ID']}**\n\n"
                f"Anomaly: {security['description']}\n\n"
                f"Risk Score: {security['risk_score']}\n\n"
                f"Action: {security['action']}"
            )
        else:
            st.success(f"✅ {row['Vehicle ID']} - Normal behavior")

elif page == "📊 Analytics Dashboard":
    st.subheader("📊 Advanced Analytics & Insights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Risk over time
        st.markdown("**Risk Trend Analysis**")
        risk_data = df.groupby("Health Status").size()
        fig = px.pie(values=risk_data.values, names=risk_data.index,
                     color_discrete_sequence=["#00C851", "#ffaa00", "#ff4444"])
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Service efficiency
        st.markdown("**Service Scheduling Efficiency**")
        sched_data = df.groupby("Last AI Action").size()
        fig = px.bar(x=sched_data.index, y=sched_data.values)
        st.plotly_chart(fig, use_container_width=True)
    
    # Alert history
    st.subheader("📜 Recent Alert History")
    if st.session_state.alert_history:
        alert_df = pd.DataFrame(st.session_state.alert_history[-10:])
        st.dataframe(alert_df, use_container_width=True)

# Auto-refresh mechanism
if auto_refresh:
    time.sleep(5)
    st.rerun()