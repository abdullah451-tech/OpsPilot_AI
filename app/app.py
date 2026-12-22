import streamlit as st
import pandas as pd
from pathlib import Path

# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "outputs" / "agent_results.csv"

st.set_page_config(
    page_title="OpsPilot AI | Operations Center",
    page_icon="⚙️",
    layout="wide"
)

# ==========================================
# 2. ENTERPRISE DARK THEME
# ==========================================

st.markdown("""
<style>

.stApp {
    background: #0B1120;
    color: #E5E7EB;
}

[data-testid="stHeader"] {
    background: rgba(11,17,32,0.95);
}

[data-testid="stSidebar"] {
    background: #111827;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

h1, h2, h3 {
    color: #F8FAFC !important;
    font-weight: 700;
}

p, label, span {
    color: #CBD5E1;
}

.metric-card {
    background: linear-gradient(145deg, #172338, #111C2E);
    border: 1px solid #26364D;
    border-radius: 14px;
    padding: 22px;
    min-height: 115px;
}

.metric-label {
    color: #94A3B8;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #2DD4BF;
    font-size: 32px;
    font-weight: 750;
    margin-top: 8px;
}

.section-card {
    background: #111C2E;
    border: 1px solid #26364D;
    border-radius: 12px;
    padding: 18px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #26364D;
    border-radius: 10px;
}

.stSelectbox div[data-baseweb="select"] {
    background: #172338;
}

.stButton button {
    background: #0D9488;
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 600;
}

.stButton button:hover {
    background: #14B8A6;
    color: white;
}

hr {
    border-color: #26364D;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. LOAD EXISTING AGENT RESULTS
# ==========================================

st.title("⚙️ OpsPilot AI")

st.caption(
    "INTELLIGENT IT INCIDENT MANAGEMENT PLATFORM"
)

st.markdown(
    "Enterprise Operations Center  |  "
    "AI-Powered Incident Analysis  |  "
    "Fictional Demonstration"
)

if not DATA_PATH.exists():
    st.error("Agent results file not found.")
    st.info("Check outputs/agent_results.csv in your project folder.")
    st.stop()

df = pd.read_csv(DATA_PATH)

if df.empty:
    st.warning("No incident records available.")
    st.stop()


# ==========================================
# 4. STANDARDIZE COLUMN NAMES
# ==========================================

df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace("-", "_")
)

def find_column(possible_names):

    for name in possible_names:
        if name in df.columns:
            return name

    return None


id_col = find_column(["incident_id", "id"])
name_col = find_column(["incident_name", "incident", "name"])
severity_col = find_column(["severity"])
priority_col = find_column(["priority"])
action_col = find_column(["action", "recommendation"])
status_col = find_column(["status"])
system_col = find_column(["affected_system", "system"])
root_col = find_column(["root_cause"])
solution_col = find_column([
    "recommended_solution", "solution"
])
runbook_col = find_column(["runbook", "runbook_content"])


# ==========================================
# 5. HANDLE PRIORITY AND SEVERITY
# ==========================================

if priority_col is None:

    if severity_col is not None:

        priority_map = {
            "critical": "P1",
            "high": "P2",
            "medium": "P3",
            "low": "P4"
        }

        df["priority"] = (
            df[severity_col]
            .astype(str)
            .str.lower()
            .map(priority_map)
            .fillna("P4")
        )

        priority_col = "priority"

    else:
        df["priority"] = "P4"
        priority_col = "priority"


if severity_col is None:

    severity_map = {
        "P1": "Critical",
        "P2": "High",
        "P3": "Medium",
        "P4": "Low"
    }

    df["severity"] = (
        df[priority_col]
        .astype(str)
        .str.upper()
        .map(severity_map)
        .fillna("Low")
    )

    severity_col = "severity"


# ==========================================
# 6. SIDEBAR
# ==========================================

st.sidebar.title("⚙️ OpsPilot AI")

st.sidebar.caption("Operations Control Center")

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Incident Management",
        "AI Recommendations",
        "System Information"
    ]
)

st.sidebar.divider()

st.sidebar.success("Agent Results Loaded")

st.sidebar.caption(
    "Powered by Retrieval-Augmented AI"
)


# ==========================================
# 7. DASHBOARD METRICS
# ==========================================

total_incidents = len(df)

critical_count = (
    df[severity_col].astype(str).str.lower()
    .eq("critical").sum()
)

high_count = (
    df[severity_col].astype(str).str.lower()
    .eq("high").sum()
)

normal_count = total_incidents - critical_count - high_count


def metric_card(label, value):

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# 8. OVERVIEW PAGE
# ==========================================

if page == "Overview":

    st.header("Operations Overview")

    st.caption("Real-time view of the demonstration incident dataset.")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        metric_card("TOTAL INCIDENTS", total_incidents)

    with col2:
        metric_card("CRITICAL INCIDENTS", critical_count)

    with col3:
        metric_card("HIGH PRIORITY", high_count)

    with col4:
        metric_card("NORMAL PRIORITY", normal_count)

    st.divider()

    st.subheader("Incident Monitoring")

    filter_priority = st.selectbox(
        "Filter by Priority",
        ["All"] + sorted(
            df[priority_col].dropna().astype(str).unique()
        )
    )

    filtered_df = df.copy()

    if filter_priority != "All":
        filtered_df = filtered_df[
            filtered_df[priority_col].astype(str)
            == filter_priority
        ]

    display_columns = [
        col for col in [
            id_col,
            name_col,
            severity_col,
            priority_col,
            action_col,
            status_col
        ]
        if col is not None
    ]

    st.dataframe(
        filtered_df[display_columns],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Incident Severity Distribution")

    severity_data = (
        df[severity_col]
        .value_counts()
        .rename_axis("Severity")
        .reset_index(name="Incidents")
    )

    st.bar_chart(
        severity_data.set_index("Severity"),
        use_container_width=True
    )


# ==========================================
# 9. INCIDENT MANAGEMENT
# ==========================================

elif page == "Incident Management":

    st.header("Incident Management")

    for index, row in df.iterrows():

        incident_name = (
            row[name_col] if name_col else f"Incident {index + 1}"
        )

        incident_id = (
            row[id_col] if id_col else f"INC-{index + 1}"
        )

        with st.expander(
            f"{incident_id} | {incident_name}"
        ):

            if severity_col:
                st.write("**Severity:**", row[severity_col])

            st.write("**Priority:**", row[priority_col])

            if system_col:
                st.write("**Affected System:**", row[system_col])

            if root_col:
                st.write("**Root Cause:**", row[root_col])

            if solution_col:
                st.write("**Recommended Solution:**", row[solution_col])

            if status_col:
                st.write("**Status:**", row[status_col])


# ==========================================
# 10. AI RECOMMENDATIONS
# ==========================================

elif page == "AI Recommendations":

    st.header("AI Recommendations")

    st.caption(
        "Recommendations generated by the OpsPilot incident agent."
    )

    for index, row in df.iterrows():

        incident_name = (
            row[name_col] if name_col else f"Incident {index + 1}"
        )

        st.markdown(
            f"### {incident_name}"
        )

        if action_col:
            st.write("**Recommended Action:**")
            st.info(str(row[action_col]))

        if solution_col:
            st.write("**Suggested Solution:**")
            st.write(str(row[solution_col]))

        if runbook_col:
            st.write("**Retrieved Runbook:**")
            st.code(str(row[runbook_col]))

        st.divider()


# ==========================================
# 11. SYSTEM INFORMATION
# ==========================================

elif page == "System Information":

    st.header("System Information")

    st.markdown("### OpsPilot AI Components")

    components = {
        "Incident Dataset": "Loaded",
        "Embedding Model": "Implemented in notebook",
        "FAISS Vector Index": "Implemented in notebook",
        "Runbook Retrieval": "Implemented in notebook",
        "AI Agent": "Implemented",
        "CSV Result Export": "Loaded",
        "Streamlit Dashboard": "Running"
    }

    for component, status in components.items():

        st.write(f"**{component}**")

        st.success(status)

    st.divider()

    st.subheader("Dataset Information")

    st.write("Total Records:", total_incidents)

    st.write("Total Columns:", len(df.columns))

    st.write("Available Fields:", ", ".join(df.columns))


# ==========================================
# 12. FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#64748B; padding:15px;">
        OpsPilot AI | Intelligent IT Incident Management<br>
        Fictional Portfolio Demonstration | AI-Powered Operations
    </div>
    """,
    unsafe_allow_html=True
)