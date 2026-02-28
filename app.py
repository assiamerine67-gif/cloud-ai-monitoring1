import streamlit as st
import sqlite3
import pandas as pd
import joblib
import plotly.express as px

st.set_page_config(
    page_title="Cloud AI Monitoring",
    page_icon="☁️",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@300;400;500&family=DM+Sans:wght@300;400;500;600&display=swap');

:root {
    --bg:       #0e1117;
    --surface:  #161b27;
    --border:   #1e2738;
    --accent:   #00d4ff;
    --accent2:  #a855f7;
    --green:    #22c55e;
    --orange:   #f97316;
    --red:      #ef4444;
    --text:     #e2e8f0;
    --muted:    #64748b;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background: var(--bg) !important;
    color: var(--text) !important;
}
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 2rem !important; max-width: 1200px; }

@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(20px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes glowPulse {
    0%, 100% { box-shadow: 0 0 5px rgba(0,212,255,0.3); }
    50%       { box-shadow: 0 0 20px rgba(0,212,255,0.6); }
}
@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50%       { transform: translateY(-5px); }
}
@keyframes shimmer {
    0%   { background-position: -200% 0; }
    100% { background-position:  200% 0; }
}

.page-header {
    border-left: 3px solid var(--accent);
    padding: 1rem 1.5rem;
    margin-bottom: 2rem;
    background: var(--surface);
    border-radius: 0 10px 10px 0;
    animation: fadeInUp 0.8s ease-out, glowPulse 3s ease-in-out infinite;
    box-shadow: 0 4px 20px rgba(0,212,255,0.1);
}
.page-header-eyebrow {
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.2em;
    color: var(--muted);
    text-transform: uppercase;
    margin-bottom: 0.25rem;
}
.page-header-title {
    font-family: 'DM Sans', sans-serif;
    font-size: 1.6rem;
    font-weight: 600;
    color: var(--text);
    letter-spacing: -0.01em;
}
.page-header-title span { color: var(--accent); }

.section-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.18em;
    color: var(--muted);
    text-transform: uppercase;
    margin-bottom: 0.75rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.section-label::after {
    content: '';
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, var(--accent), transparent);
}

[data-testid="metric-container"] {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    padding: 1.2rem 1.4rem !important;
    transition: all 0.3s ease !important;
}
[data-testid="metric-container"]:hover {
    transform: translateY(-5px) !important;
    box-shadow: 0 10px 30px rgba(0,212,255,0.2) !important;
    border-color: var(--accent) !important;
}
[data-testid="stMetricValue"] {
    font-family: 'DM Mono', monospace !important;
    font-size: 1.8rem !important;
    font-weight: 500 !important;
    color: var(--accent) !important;
}

[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border) !important;
}
.sidebar-brand {
    font-family: 'DM Mono', monospace;
    font-size: 0.8rem;
    letter-spacing: 0.15em;
    color: var(--accent) !important;
    text-transform: uppercase;
    padding: 0.8rem 1rem;
    margin: 0.5rem 0.5rem 1rem;
    border-left: 3px solid var(--accent);
    border-radius: 0 10px 10px 0;
    background: rgba(0,212,255,0.06);
    animation: glowPulse 3s ease-in-out infinite;
    box-shadow: 0 4px 20px rgba(0,212,255,0.1);
}
[data-testid="stSidebar"] .stRadio label {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.88rem !important;
    padding: 0.55rem 0.9rem !important;
    border-radius: 7px !important;
    border: 1px solid transparent !important;
    transition: all 0.25s ease !important;
}
[data-testid="stSidebar"] .stRadio label:hover {
    background: rgba(0,212,255,0.08) !important;
    border-color: var(--accent) !important;
    transform: translateX(6px) !important;
    box-shadow: 0 5px 15px rgba(0,212,255,0.2) !important;
}

.stButton > button {
    background: linear-gradient(135deg, var(--accent), #0099cc) !important;
    color: #000 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.75rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.6rem 1.8rem !important;
    transition: all 0.3s ease !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 10px 25px rgba(0,212,255,0.4) !important;
}

[data-testid="stSelectbox"] > div > div {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.85rem !important;
    transition: all 0.3s ease !important;
}
[data-testid="stSelectbox"] > div > div:hover {
    border-color: var(--accent) !important;
}

div[data-testid="stPlotlyChart"] {
    border-radius: 12px !important;
    overflow: hidden !important;
    transition: all 0.4s ease !important;
}
div[data-testid="stPlotlyChart"]:hover {
    transform: translateY(-5px) !important;
    box-shadow: 0 15px 35px rgba(0,212,255,0.2) !important;
}

.stDataFrame {
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    overflow: hidden !important;
}
.stDataFrame:hover {
    box-shadow: 0 10px 30px rgba(0,0,0,0.3) !important;
    border-color: var(--accent) !important;
}

/* ── RESULT CARD ── */
.result-card {
    background: var(--surface);
    border-radius: 12px;
    padding: 2rem;
    text-align: center;
    margin-top: 1.5rem;
    border: 1px solid var(--border);
    transition: all 0.4s ease;
    animation: fadeInUp 0.8s ease-out forwards;
}
.result-card:hover {
    transform: translateY(-10px) scale(1.02);
    box-shadow: 0 20px 40px rgba(0,0,0,0.3);
}
.result-card.result-active   { border-color: var(--green)  !important; box-shadow: 0 0 20px rgba(34,197,94,0.2); }
.result-card.result-degraded { border-color: var(--orange) !important; box-shadow: 0 0 20px rgba(249,115,22,0.2); }
.result-card.result-failed   { border-color: var(--red)    !important; box-shadow: 0 0 20px rgba(239,68,68,0.2); }

.result-dot   { font-size: 2.5rem; margin-bottom: 0.5rem; }
.result-eyebrow {
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.2em;
    color: var(--muted);
    text-transform: uppercase;
    margin-bottom: 0.5rem;
}
.result-state {
    font-family: 'DM Mono', monospace;
    font-size: 2.2rem;
    font-weight: 500;
    letter-spacing: 0.1em;
    margin-bottom: 0.5rem;
}
.state-active   { color: var(--green); }
.state-degraded { color: var(--orange); }
.state-failed   { color: var(--red); }

.result-desc {
    font-size: 0.85rem;
    color: var(--muted);
    margin-bottom: 1.5rem;
}
.threat-wrap {
    max-width: 320px;
    margin: 0 auto;
}
.threat-row {
    display: flex;
    justify-content: space-between;
    font-family: 'DM Mono', monospace;
    font-size: 0.75rem;
    color: var(--muted);
    margin-bottom: 0.4rem;
}
.threat-bg {
    height: 8px;
    background: var(--border);
    border-radius: 4px;
    overflow: hidden;
}
.threat-fill {
    height: 100%;
    border-radius: 4px;
    transition: width 1.5s cubic-bezier(0.4, 0, 0.2, 1);
}
</style>
""", unsafe_allow_html=True)

# ── SIDEBAR ──
with st.sidebar:
    st.markdown('<div class="sidebar-brand">☁ Cloud Monitor</div>', unsafe_allow_html=True)

menu = st.sidebar.radio(
    "",
    ["🏠 Home", "📊 Monitoring", "🤖 AI Prediction", "📈 Statistics"],
    label_visibility="collapsed"
)

# ── DATABASE ──
conn = sqlite3.connect("cloud.db")
df = pd.read_sql_query("SELECT * FROM server_metrics", conn)
conn.close()

PLOT_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="#161b27",
    font=dict(family="DM Sans, sans-serif", color="#e2e8f0", size=12),
    xaxis=dict(gridcolor="#1e2738", zerolinecolor="#1e2738", showline=False),
    yaxis=dict(gridcolor="#1e2738", zerolinecolor="#1e2738", showline=False),
    margin=dict(l=10, r=10, t=40, b=10),
)

# ── HOME ──
if menu == "🏠 Home":
    st.markdown("""
    <div class="page-header">
        <div class="page-header-eyebrow">Cloud AI Monitoring System — Dashboard</div>
        <div class="page-header-title">Server Monitoring <span>&</span> AI Prediction</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-label">Overview</div>', unsafe_allow_html=True)
    st.write("This system simulates cloud servers, stores metrics in a database, and uses Machine Learning to predict server failures.")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-label">Fleet Metrics</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Records",  len(df))
    col2.metric("Average CPU",    round(df["cpu"].mean(), 2))
    col3.metric("Average Memory", round(df["memory"].mean(), 2))

# ── MONITORING ──
elif menu == "📊 Monitoring":
    st.markdown("""
    <div class="page-header">
        <div class="page-header-eyebrow">Real-Time Infrastructure — Live Feed</div>
        <div class="page-header-title">Server <span>Monitoring</span></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-label">Select Server</div>', unsafe_allow_html=True)
    server_id   = st.selectbox("Server ID", df["server_id"].unique(), label_visibility="collapsed")
    server_data = df[df["server_id"] == server_id]

    fig_cpu = px.line(server_data, y="cpu",    title="CPU Usage Over Time")
    fig_mem = px.line(server_data, y="memory", title="Memory Usage Over Time")
    fig_net = px.line(
        server_data,
        y=server_data["network"] * 10,
        title="Network Usage Over Time (MB)"
    )
    fig_cpu.update_traces(line_color="#00d4ff", line_width=2)
    fig_mem.update_traces(line_color="#a855f7", line_width=2)
    fig_net.update_traces(line_color="#22c55e", line_width=2)
    for fig in [fig_cpu, fig_mem, fig_net]:
        fig.update_layout(**PLOT_LAYOUT)

    st.markdown('<div class="section-label">CPU</div>', unsafe_allow_html=True)
    st.plotly_chart(fig_cpu, use_container_width=True)
    st.markdown('<div class="section-label">Memory</div>', unsafe_allow_html=True)
    st.plotly_chart(fig_mem, use_container_width=True)
    st.markdown('<div class="section-label">Network</div>', unsafe_allow_html=True)
    st.plotly_chart(fig_net, use_container_width=True)

# ── AI PREDICTION ──
elif menu == "🤖 AI Prediction":
    st.markdown("""
    <div class="page-header">
        <div class="page-header-eyebrow">Neural Inference Engine — v2.4</div>
        <div class="page-header-title">Server State <span>Prediction</span></div>
    </div>
    """, unsafe_allow_html=True)

    try:
        model = joblib.load("cloud_model.pkl")
    except Exception as e:
        st.error(f"❌ Impossible de charger le modèle : {e}")
        st.stop()

    st.markdown('<div class="section-label">Diagnostic Input</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    cpu     = col1.slider("CPU Usage (%)",      0, 100,  40)
    memory  = col2.slider("Memory Usage (%)",   0, 100,  40)
    network = col3.slider("Network Usage (MB)", 0, 1000, 400)
    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("Run Prediction"):
        try:
            network_normalized = network / 10
            prediction = model.predict([[cpu, memory, network_normalized]])
            threat = min(100, int(cpu * 0.4 + memory * 0.4 + network_normalized * 0.2))

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown('<div class="section-label">Prediction Result</div>', unsafe_allow_html=True)

            if prediction[0] == 0:
                color  = "#22c55e"
                label  = "🟢 ACTIVE"
                desc   = "All systems nominal — no anomalies detected"
                border = "result-active"
            elif prediction[0] == 1:
                color  = "#f97316"
                label  = "🟡 DEGRADED"
                desc   = "Performance degradation detected — monitor closely"
                border = "result-degraded"
            else:
                color  = "#ef4444"
                label  = "🔴 FAILED"
                desc   = "Critical failure imminent — immediate action required"
                border = "result-failed"

            # Carte résultat via colonnes Streamlit natives + HTML minimal
            col_a, col_b, col_c = st.columns([1, 2, 1])
            with col_b:
                st.markdown(f"""
                <div style="
                    background:#161b27;
                    border:1px solid {color};
                    border-radius:14px;
                    padding:2rem 1.5rem;
                    text-align:center;
                    box-shadow: 0 0 30px {color}33;
                    margin-top:0.5rem;
                ">
                    <div style="font-size:2.5rem;margin-bottom:0.5rem;">{label.split()[0]}</div>
                    <div style="font-family:'DM Mono',monospace;font-size:0.6rem;letter-spacing:0.2em;color:#64748b;text-transform:uppercase;margin-bottom:0.4rem;">Prediction Result</div>
                    <div style="font-family:'DM Mono',monospace;font-size:2rem;font-weight:500;color:{color};letter-spacing:0.1em;margin-bottom:0.5rem;">{label.split(None,1)[1]}</div>
                    <div style="font-size:0.85rem;color:#64748b;margin-bottom:1.5rem;">{desc}</div>
                    <div style="display:flex;justify-content:space-between;font-family:'DM Mono',monospace;font-size:0.75rem;color:#64748b;margin-bottom:0.4rem;">
                        <span>Threat Index</span><span>{threat}%</span>
                    </div>
                    <div style="height:8px;background:#1e2738;border-radius:4px;overflow:hidden;">
                        <div style="height:100%;width:{threat}%;background:{color};border-radius:4px;transition:width 1s ease;"></div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

        except Exception as e:
            st.error(f"❌ Erreur lors de la prédiction : {e}")

# ── STATISTICS ──
elif menu == "📈 Statistics":
    st.markdown("""
    <div class="page-header">
        <div class="page-header-eyebrow">Analytics Engine — Fleet Overview</div>
        <div class="page-header-title">Server <span>Statistics</span></div>
    </div>
    """, unsafe_allow_html=True)

    state_count = df["state"].value_counts().reset_index()
    state_count.columns = ["State", "Count"]

    st.markdown('<div class="section-label">State Distribution</div>', unsafe_allow_html=True)
    fig_pie = px.pie(
        state_count, values="Count", names="State",
        color_discrete_sequence=["#00d4ff", "#a855f7", "#22c55e", "#f97316"]
    )
    fig_pie.update_traces(textfont=dict(family="DM Mono", size=12))
    fig_pie.update_layout(**PLOT_LAYOUT)
    st.plotly_chart(fig_pie, use_container_width=True)

    st.markdown('<div class="section-label">Raw Data</div>', unsafe_allow_html=True)
    st.dataframe(df.tail(20))