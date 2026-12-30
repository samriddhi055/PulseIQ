import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import sqlite3
import json

from pathlib import Path


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="PhonePe | Market Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# PROJECT PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "Data"
PROCESSED_DIR = DATA_DIR / "Processed"
ENGINEERED_DIR = DATA_DIR / "Engineered"
RESULTS_DIR = DATA_DIR / "Results"
RESEARCH_DIR = DATA_DIR / "Research"

CONFIG_DIR = BASE_DIR / "Config"

DB_PATH = PROCESSED_DIR / "phonepe.db"


# ============================================================
# CUSTOM DASHBOARD STYLING
# ============================================================
# ============================================================
# GLOBAL DESIGN SYSTEM
# ============================================================

st.markdown("""
<style>

/* ==========================================================
   GLOBAL APPLICATION
   ========================================================== */

.stApp {
    background-color: #F8F9FC;
    color: #202124;
}

.block-container {
    padding-top: 3.5rem;
    padding-bottom: 2rem;
    padding-left: 2.5rem;
    padding-right: 2.5rem;
    max-width: 1550px;
}

html, body, .stApp {
    font-family: "Segoe UI", Arial, sans-serif;
}

[data-testid="stHeader"] {
    background-color: #F8F9FC;
}

/* ==========================================================
   SIDEBAR
   ========================================================== */

[data-testid="stSidebar"] {
    background-color: #3D1766;
    border-right: none;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] h4 {
    color: #FFFFFF;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #F2EDF9;
    font-size: 14px;
}

[data-testid="stSidebar"] 
[data-testid="stCaptionContainer"] p {
    color: #D9C9EB;
    font-size: 12px;
}

[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.16);
    margin-top: 12px;
    margin-bottom: 12px;
}

/* Sidebar navigation */

[data-testid="stSidebar"]
[role="radiogroup"] {
    gap: 5px;
}

[data-testid="stSidebar"]
[role="radiogroup"] label {
    padding: 9px 12px;
    border-radius: 7px;
    width: 100%;
    cursor: pointer;
}

[data-testid="stSidebar"]
[role="radiogroup"] label:hover {
    background-color: rgba(255,255,255,0.09);
}

[data-testid="stSidebar"]
[role="radiogroup"] label:has(input:checked) {
    background-color: rgba(255,255,255,0.17);
}

[data-testid="stSidebar"]
[role="radiogroup"] label:has(input:checked) p {
    color: #FFFFFF;
    font-weight: 600;
}

/* Sidebar dropdowns */

[data-testid="stSidebar"]
[data-baseweb="select"] > div {
    background-color: #FFFFFF;
    border-radius: 7px;
    border: 1px solid #E4DAF0;
    color: #202124;
}

[data-testid="stSidebar"]
[data-baseweb="select"] div {
    color: #202124;
}

/* ==========================================================
   BRANDING
   ========================================================== */

.brand-title {
    font-size: 29px;
    font-weight: 700;
    color: #FFFFFF;
    letter-spacing: -0.8px;
    line-height: 1.3;
    margin-bottom: 3px;
}

.brand-subtitle {
    font-size: 13px;
    font-weight: 400;
    color: #DDCAEF;
    line-height: 1.5;
    margin-bottom: 8px;
}

/* ==========================================================
   PAGE HEADINGS
   ========================================================== */

.dashboard-title {
    font-size: 29px;
    font-weight: 650;
    color: #211A30;
    letter-spacing: -0.6px;
    line-height: 1.3;
    margin-bottom: 2px;
}

.dashboard-subtitle {
    font-size: 14px;
    font-weight: 400;
    color: #667085;
    line-height: 1.5;
    margin-top: 0px;
    margin-bottom: 8px;
}

.section-title {
    font-size: 20px;
    font-weight: 600;
    color: #262037;
    letter-spacing: -0.3px;
    margin-top: 10px;
    margin-bottom: 4px;
    line-height: 1.4;
}

/* ==========================================================
   KPI CARDS
   ========================================================== */

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E6E8EF;
    border-radius: 12px;
    padding: 17px 19px;
    min-height: 135px;
    box-shadow: none;
}

[data-testid="stMetricLabel"] p {
    color: #667085 !important;
    font-size: 14px !important;
    font-weight: 500 !important;
    line-height: 1.4;
}

[data-testid="stMetricValue"] {
    color: #5F259F;
    font-size: clamp(22px, 2vw, 30px);
    font-weight: 650;
    letter-spacing: -0.6px;
    line-height: 1.4;
    margin-top: 4px;
    margin-bottom: 4px;
}

[data-testid="stMetricValue"] > div {
    font-size: inherit;
    font-weight: inherit;
    overflow-wrap: anywhere;
    white-space: normal;
}

[data-testid="stMetricDelta"] {
    font-size: 13px;
    font-weight: 500;
}

/* ==========================================================
   BUSINESS INSIGHTS
   ========================================================== */

.insight-box {
    background-color: #FFFFFF;
    border: 1px solid #E6E8EF;
    border-radius: 10px;
    padding: 17px 20px;
    color: #475467;
    font-size: 14px;
    font-weight: 400;
    line-height: 1.65;
    margin-top: 4px;
    margin-bottom: 4px;
    box-shadow: none;
}

.insight-box b,
.insight-box strong {
    color: #302346;
    font-weight: 600;
}

/* ==========================================================
   CHART CONTAINERS
   ========================================================== */

[data-testid="stPlotlyChart"] {
    background-color: #FFFFFF;
    border: 1px solid #E6E8EF;
    border-radius: 12px;
    padding: 10px;
    overflow: hidden;
}

/* ==========================================================
   FILTERS AND DROPDOWNS
   ========================================================== */

[data-testid="stSelectbox"]
[data-baseweb="select"] > div {

    border: 1px solid #DFE3EB;
    border-radius: 8px;
    background-color: #FFFFFF;
    min-height: 40px;
}

[data-testid="stMultiSelect"]
[data-baseweb="select"] > div {

    border: 1px solid #DFE3EB;
    border-radius: 8px;
    background-color: #FFFFFF;
}

[data-testid="stNumberInput"]
[data-baseweb="input"] {

    border-radius: 8px;
    background-color: #FFFFFF;
}

[data-testid="stSelectbox"] label p,
[data-testid="stMultiSelect"] label p,
[data-testid="stSlider"] label p,
[data-testid="stNumberInput"] label p {

    font-size: 14px;
    font-weight: 500;
}

[data-baseweb="tag"] {
    background-color: #5F259F;
    border-radius: 5px;
}

/* ==========================================================
   DOWNLOAD BUTTONS
   ========================================================== */

[data-testid="stDownloadButton"] button {
    background-color: #5F259F;
    color: #FFFFFF;
    border: 1px solid #5F259F;
    border-radius: 8px;
    padding: 9px 18px;
    font-size: 14px;
    font-weight: 500;
    min-height: 42px;
}

[data-testid="stDownloadButton"] button p {
    color: #FFFFFF;
}

[data-testid="stDownloadButton"] button:hover {
    background-color: #4C1D85;
    border-color: #4C1D85;
    color: #FFFFFF;
}

[data-testid="stDownloadButton"] button:disabled {
    opacity: 0.50;
}

/* ==========================================================
   EXPANDERS
   ========================================================== */

[data-testid="stExpander"] {
    background-color: #FFFFFF;
    border: 1px solid #E6E8EF;
    border-radius: 10px;
    overflow: hidden;
}

[data-testid="stExpander"] details {
    border: none;
}

[data-testid="stExpander"] summary {
    font-weight: 500;
}

/* ==========================================================
   TABLES
   ========================================================== */

[data-testid="stDataFrame"] {
    border-radius: 10px;
    overflow: hidden;
    border: 1px solid #E6E8EF;
}

/* ==========================================================
   CAPTIONS AND DIVIDERS
   ========================================================== */

[data-testid="stCaptionContainer"] p {
    color: #667085;
    font-size: 13px;
    line-height: 1.5;
}

hr {
    border-color: #E6E8EF;
    margin-top: 14px;
    margin-bottom: 14px;
}

/* ==========================================================
   RESPONSIVE DESIGN
   ========================================================== */

@media (max-width: 900px) {

    .block-container {
        padding-left: 1.3rem;
        padding-right: 1.3rem;
    }

    .dashboard-title {
        font-size: 25px;
    }

    .section-title {
        font-size: 19px;
    }

    [data-testid="stMetricValue"] {
        font-size: 24px;
    }

    [data-testid="stMetric"] {
        min-height: 120px;
        padding: 15px;
    }
}

@media (max-width: 600px) {

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .dashboard-title {
        font-size: 23px;
    }

    .insight-box {
        padding: 14px;
        font-size: 14px;
    }
}
/* Executive overview refinements */

.insight-title {
    font-size: 15px;
    font-weight: 600;
    color: #382653;
    margin-bottom: 7px;
}

.insight-box {
    background-color: #FFFFFF;
    border: 1px solid #E6E8EF;
    border-radius: 12px;
    padding: 18px 20px;
    line-height: 1.6;
    font-size: 14px;
    color: #525866;
    min-height: 112px;
    margin-top: 0;
    margin-bottom: 0;
}

.insight-box b {
    color: #282035;
    font-weight: 600;
}

.section-title {
    font-size: 20px;
    font-weight: 600;
    color: #241B35;
    margin-top: 12px;
    margin-bottom: 2px;
}

[data-testid="stPlotlyChart"] {
    background-color: #FFFFFF;
    border: 1px solid #E6E8EF;
    border-radius: 12px;
    padding: 8px;
}

[data-testid="stMetric"] {
    min-height: 132px;
}

[data-testid="stMain"] h4 {
    font-size: 18px;
    font-weight: 600;
    color: #2C2240;
    letter-spacing: -0.2px;
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# LOAD DATASETS
# ============================================================

@st.cache_data
def load_data():

    transactions = pd.read_csv(
        PROCESSED_DIR / "aggregated_transactions.csv"
    )

    users = pd.read_csv(
        PROCESSED_DIR / "aggregated_users.csv"
    )

    merchants = pd.read_csv(
        PROCESSED_DIR / "aggregated_merchants.csv"
    )

    return transactions, users, merchants


transactions, users, merchants = load_data()
# ============================================================
# LOAD INDIA GEOJSON
# ============================================================

@st.cache_data
def load_india_map():

    map_path = BASE_DIR / "assets" / "india_states.geojson"

    with open(map_path, "r", encoding="utf-8-sig") as file:
        india_geojson = json.load(file)

    return india_geojson


india_geojson = load_india_map()

# ============================================================
# NUMBER FORMATTING
# ============================================================

def format_number(value):

    if pd.isna(value):
        return "N/A"

    if value >= 10000000:
        return f"{value / 10000000:,.2f} Cr"

    elif value >= 100000:
        return f"{value / 100000:,.2f} L"

    elif value >= 1000:
        return f"{value / 1000:,.2f} K"

    return f"{value:,.0f}"


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        '<div class="brand-title">PulseIQ</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-subtitle">'
        'Merchant Expansion & Market Intelligence'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Executive Overview",
            "Market Intelligence",
            "Growth Analytics",
            "Opportunity Explorer",
            "Expansion Simulator"
        ]
    )

    st.divider()

    st.subheader("Filters")

    years = sorted(
        transactions["Year"].unique(),
        reverse=True
    )

    selected_year = st.selectbox(
        "Select Year",
        years
    )

    quarters = sorted(
        transactions.loc[
            transactions["Year"] == selected_year,
            "Quarter"
        ].unique(),
        reverse=True
    )

    selected_quarter = st.selectbox(
        "Select Quarter",
        quarters,
        format_func=lambda x: f"Q{x}"
    )

    states = ["All India"] + sorted(
        transactions["State"].unique().tolist()
    )

    selected_state = st.selectbox(
        "Select State",
        states
    )

    st.divider()

    st.caption("Data Source: PhonePe Pulse")
    st.caption("Independent Analytics Project")


# ============================================================
# FILTER DATASETS
# ============================================================

def filter_data(df):

    filtered = df[
        (df["Year"] == selected_year) &
        (df["Quarter"] == selected_quarter)
    ].copy()

    if selected_state != "All India":

        filtered = filtered[
            filtered["State"] == selected_state
        ]

    return filtered


filtered_transactions = filter_data(transactions)
filtered_users = filter_data(users)
filtered_merchants = filter_data(merchants)
# ============================================================
# PREVIOUS QUARTER CALCULATIONS
# ============================================================

def get_previous_quarter(year, quarter):

    if quarter == 1:
        return year - 1, 4

    return year, quarter - 1


previous_year, previous_quarter = get_previous_quarter(
    selected_year,
    selected_quarter
)


# Filter previous quarter data
def get_previous_data(df):

    previous_data = df[
        (df["Year"] == previous_year) &
        (df["Quarter"] == previous_quarter)
    ].copy()

    if selected_state != "All India":

        previous_data = previous_data[
            previous_data["State"] == selected_state
        ]

    return previous_data


previous_transactions = get_previous_data(transactions)
previous_users = get_previous_data(users)
previous_merchants = get_previous_data(merchants)


# Calculate previous quarter KPIs
prev_total_transactions = previous_transactions[
    "Transaction_Count"
].sum(min_count=1)

prev_total_users = previous_users[
    "Registered_Users"
].sum(min_count=1)

prev_total_merchants = previous_merchants[
    "Registered_Merchants"
].sum(min_count=1)

prev_transactions_per_user = (
    prev_total_transactions / prev_total_users
    if pd.notna(prev_total_users) and prev_total_users > 0
    else np.nan
)


# Reusable growth calculation function
def calculate_growth(current, previous):

    if pd.isna(current) or pd.isna(previous) or previous == 0:
        return None

    growth = ((current - previous) / previous) * 100

    return f"{growth:+.2f}%"


# ============================================================
# EXECUTIVE OVERVIEW
# ============================================================

if page == "Executive Overview":

    st.markdown(
        '<div class="dashboard-title">'
        'Executive Overview</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="dashboard-subtitle">'
        f'{selected_state} • Q{selected_quarter} {selected_year}'
        f' • Digital Payments Performance'
        f'</div>',
        unsafe_allow_html=True
    )

    # Calculate KPIs

    total_transactions = (
        filtered_transactions["Transaction_Count"].sum()
    )

    total_users = (
        filtered_users["Registered_Users"].sum()
    )

    total_merchants = (
        filtered_merchants["Registered_Merchants"].sum()
    )

    transactions_per_user = (
        total_transactions / total_users
        if total_users > 0 else np.nan
    )

    users_per_merchant = (
        total_users / total_merchants
        if total_merchants > 0 else np.nan
    )

       # ============================================================
    # KPI CARDS WITH QUARTERLY GROWTH
    # ============================================================

    transaction_growth = calculate_growth(
        total_transactions,
        prev_total_transactions
    )

    user_growth = calculate_growth(
        total_users,
        prev_total_users
    )

    merchant_growth = calculate_growth(
        total_merchants,
        prev_total_merchants
    )

    activity_growth = calculate_growth(
        transactions_per_user,
        prev_transactions_per_user
    )

    # Display comparison period
    if not previous_transactions.empty:

        st.caption(
            f"Quarterly comparison with Q{previous_quarter} "
            f"{previous_year}"
        )

    else:

        st.caption(
            "Previous quarter data is unavailable."
        )

    # Create four KPI cards
    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            label="Total Transactions",
            value=format_number(total_transactions),
            delta=transaction_growth,
            delta_color="normal",
            help=(
                "Total transactions recorded during the selected "
                "quarter and percentage change from the previous quarter."
            )
        )

    with col2:

        st.metric(
            label="Registered Users",
            value=format_number(total_users),
            delta=user_growth,
            delta_color="normal",
            help=(
                "Total registered users at the end of the selected "
                "quarter and quarterly growth."
            )
        )

    with col3:

        st.metric(
            label="Registered Merchants",
            value=format_number(total_merchants),
            delta=merchant_growth,
            delta_color="normal",
            help=(
                "Total registered merchants and quarterly "
                "merchant network growth."
            )
        )

    with col4:

        st.metric(
            label="Transactions per User",
            value=(
                f"{transactions_per_user:.2f}"
                if pd.notna(transactions_per_user)
                else "N/A"
            ),
            delta=activity_growth,
            delta_color="normal",
            help=(
                "Quarterly transactions divided by the registered "
                "user base. An indicator of payment activity."
            )
        )

    
    # ============================================================
    # DYNAMIC BUSINESS INSIGHTS
    # ============================================================

    st.markdown(
        '<div class="section-title">Business Insights</div>',
        unsafe_allow_html=True
    )

    def growth_percentage(current, previous):
        if pd.isna(previous) or previous <= 0:
            return None

        return ((current - previous) / previous) * 100

    txn_pct = growth_percentage(
        total_transactions,
        prev_total_transactions
    )

    user_pct = growth_percentage(
        total_users,
        prev_total_users
    )

    merchant_pct = growth_percentage(
        total_merchants,
        prev_total_merchants
    )

    activity_pct = growth_percentage(
        transactions_per_user,
        prev_transactions_per_user
    )

    insight1, insight2 = st.columns(2)

    with insight1:

        if txn_pct is not None:

            direction = (
                "increased" if txn_pct > 0
                else "decreased" if txn_pct < 0
                else "remained unchanged"
            )

            change_text = (
                f"{direction} by {abs(txn_pct):.2f}%"
                if txn_pct != 0 else direction
            )

            st.markdown(
                f"""
                <div class="insight-box">
                <b>📈 Transaction Performance</b><br><br>
                {selected_state} recorded
                <b>{format_number(total_transactions)}</b>
                transactions during Q{selected_quarter} {selected_year}.
                Transaction volume <b>{change_text}</b>
                compared with the previous quarter.
                </div>
                """,
                unsafe_allow_html=True
            )

        else:
            st.info("Previous quarter data is unavailable.")

    with insight2:

        if user_pct is not None and merchant_pct is not None:

            growth_gap = user_pct - merchant_pct

            if growth_gap > 0:

                coverage_title = "Potential Expansion Opportunity"

                coverage_message = (
                    f"User growth exceeded merchant growth by "
                    f"<b>{growth_gap:.2f} percentage points</b>. "
                    "This market may require additional merchant "
                    "coverage. District-level investigation is recommended."
                )

            elif growth_gap < 0:

                coverage_title = "Improving Merchant Coverage"

                coverage_message = (
                    f"Merchant growth exceeded user growth by "
                    f"<b>{abs(growth_gap):.2f} percentage points</b>. "
                    "Merchant availability per registered user "
                    "is improving."
                )

            else:

                coverage_title = "Balanced Growth"

                coverage_message = (
                    "Registered users and merchants are growing "
                    "at the same rate."
                )

            st.markdown(
                f"""
                <div class="insight-box">
                <b>🎯 {coverage_title}</b><br><br>
                {coverage_message}
                </div>
                """,
                unsafe_allow_html=True
            )

        else:
            st.info("Growth comparison is unavailable.")

    st.write("")

    # ============================================================
    # INTERACTIVE HISTORICAL PERFORMANCE
    # ============================================================

    st.markdown(
        '<div class="section-title">Historical Performance</div>',
        unsafe_allow_html=True
    )

    # Prepare historical datasets

    hist_transactions = transactions.copy()
    hist_users = users.copy()
    hist_merchants = merchants.copy()

    # Apply state filter

    if selected_state != "All India":

        hist_transactions = hist_transactions[
            hist_transactions["State"] == selected_state
        ]

        hist_users = hist_users[
            hist_users["State"] == selected_state
        ]

        hist_merchants = hist_merchants[
            hist_merchants["State"] == selected_state
        ]

    # Quarterly aggregation

    history = pd.concat(
        [
            hist_transactions.groupby(
                ["Year", "Quarter"]
            )["Transaction_Count"].sum(min_count=1),

            hist_users.groupby(
                ["Year", "Quarter"]
            )["Registered_Users"].sum(min_count=1),

            hist_merchants.groupby(
                ["Year", "Quarter"]
            )["Registered_Merchants"].sum(min_count=1)
        ],
        axis=1
    ).reset_index()

    history = history.sort_values(
        ["Year", "Quarter"]
    ).reset_index(drop=True)

    # Calculate additional metrics

    history["Transactions_Per_User"] = (
        history["Transaction_Count"] /
        history["Registered_Users"].replace(0, np.nan)
    ).round(2)

    history["Users_Per_Merchant"] = (
        history["Registered_Users"] /
        history["Registered_Merchants"].replace(0, np.nan)
    ).round(2)

    # Restrict history to selected quarter

    history = history[
        (history["Year"] < selected_year) |
        (
            (history["Year"] == selected_year) &
            (history["Quarter"] <= selected_quarter)
        )
    ].copy()

    history["Period"] = (
        history["Year"].astype(str)
        + " Q"
        + history["Quarter"].astype(str)
    )

    # Interactive controls

    chart_col1, chart_col2 = st.columns([2, 1])

    metric_options = {
        "Total Transactions": "Transaction_Count",
        "Registered Users": "Registered_Users",
        "Registered Merchants": "Registered_Merchants",
        "Transactions per User": "Transactions_Per_User",
        "Users per Merchant": "Users_Per_Merchant"
    }

    with chart_col1:

        selected_metric = st.selectbox(
            "Select Performance Metric",
            list(metric_options.keys()),
            key="overview_historical_metric"
        )

    with chart_col2:

        selected_range = st.selectbox(
            "Time Range",
            [
                "Last 4 Quarters",
                "Last 8 Quarters",
                "Last 12 Quarters",
                "All Quarters"
            ],
            index=1,
            key="overview_historical_range"
        )

    range_options = {
        "Last 4 Quarters": 4,
        "Last 8 Quarters": 8,
        "Last 12 Quarters": 12,
        "All Quarters": len(history)
    }

    chart_data = history.tail(
        range_options[selected_range]
    ).copy()

    metric_column = metric_options[selected_metric]

    # Create interactive line chart

    

        # ========================================================
    # HISTORICAL PERFORMANCE CHART
    # ========================================================

    fig_history = go.Figure()

    is_ratio_metric = metric_column in [

        "Transactions_Per_User",

        "Users_Per_Merchant"
    ]

    def overview_chart_label(value):

        if pd.isna(value):
            return "N/A"

        if is_ratio_metric:
            return f"{value:,.2f}"

        return format_number(value)

    history_labels = (

        chart_data[metric_column]

        .apply(overview_chart_label)
    )

    fig_history.add_trace(

        go.Scatter(

            x=chart_data["Period"],

            y=chart_data[metric_column],

            mode="lines+markers",

            name=selected_metric,

            line=dict(

                color="#5F259F",

                width=3,

                shape="linear"
            ),

            marker=dict(

                size=7,

                color="#5F259F",

                line=dict(

                    color="white",

                    width=1.5
                )
            ),

            fill="tozeroy",

            fillcolor="rgba(95,37,159,0.055)",

            customdata=history_labels.to_numpy(),

            hovertemplate=(

                "<b>%{x}</b><br>"

                + selected_metric

                + ": %{customdata}"

                + "<extra></extra>"
            )
        )
    )

    fig_history.update_layout(

        template="plotly_white",

        height=390,

        showlegend=False,

        hovermode="x unified",

        paper_bgcolor="#FFFFFF",

        plot_bgcolor="#FFFFFF",

        margin=dict(

            l=30,

            r=35,

            t=30,

            b=45
        ),

        font=dict(

            family="Segoe UI, Arial, sans-serif",

            size=12,

            color="#667085"
        ),

        hoverlabel=dict(

            bgcolor="#FFFFFF",

            bordercolor="#E5DAF2",

            font_size=13,

            font_color="#302044"
        )
    )

    history_periods = chart_data["Period"].tolist()

    history_interval = max(

        1,

        int(np.ceil(len(history_periods) / 10))
    )

    history_ticks = history_periods[::history_interval]

    if (
        history_periods
        and history_periods[-1] not in history_ticks
    ):

        history_ticks.append(history_periods[-1])

    fig_history.update_xaxes(

        title=None,

        showgrid=False,

        tickmode="array",

        tickvals=history_ticks,

        tickangle=-25 if len(history_ticks) > 8 else 0,

        tickfont=dict(

            size=12,

            color="#667085"
        ),

        showline=True,

        linecolor="#E6E8EF",

        automargin=True
    )

    # Indian number formatting

    max_history_value = chart_data[
        metric_column
    ].max()

    if (
        pd.notna(max_history_value)
        and max_history_value > 0
    ):

        y_ticks = np.linspace(

            0,

            max_history_value,

            6
        )

        fig_history.update_yaxes(

            tickmode="array",

            tickvals=y_ticks,

            ticktext=[

                overview_chart_label(value)

                for value in y_ticks
            ]
        )

    fig_history.update_yaxes(

        title=None,

        showgrid=True,

        gridcolor="#EDF0F5",

        gridwidth=1,

        zeroline=False,

        rangemode="tozero",

        automargin=True
    )

    st.plotly_chart(

        fig_history,

        width="stretch",

        key="overview_history_chart",

        config={

            "displaylogo": False,

            "displayModeBar": False,

            "scrollZoom": False
        }
    )

    # Concise historical summary

    if len(chart_data) >= 2:

        first_value = chart_data[
            metric_column
        ].iloc[0]

        last_value = chart_data[
            metric_column
        ].iloc[-1]

        first_period = chart_data[
            "Period"
        ].iloc[0]

        last_period = chart_data[
            "Period"
        ].iloc[-1]

        historical_growth = growth_percentage(

            last_value,

            first_value
        )

        if historical_growth is not None:

            direction = (

                "increased" if historical_growth > 0

                else "decreased" if historical_growth < 0

                else "remained unchanged"
            )

            if historical_growth != 0:

                st.caption(

                    f"{selected_metric} {direction} by "
                    f"{abs(historical_growth):.2f}% "
                    f"between {first_period} and {last_period}."

                )

            else:

                st.caption(

                    f"{selected_metric} remained unchanged "
                    f"between {first_period} and {last_period}."

                )

    st.divider()
    
    # ============================================================
    # INTERACTIVE INDIA MAP
    # ============================================================

    st.markdown(
        '<div class="section-title">'
        'State-wise performance</div>',
        unsafe_allow_html=True
    )

    # Filter transactions by selected period
    map_transactions = transactions[
        (transactions["Year"] == selected_year) &
        (transactions["Quarter"] == selected_quarter)
    ].copy()

    map_users = users[
        (users["Year"] == selected_year) &
        (users["Quarter"] == selected_quarter)
    ].copy()

    map_merchants = merchants[
        (merchants["Year"] == selected_year) &
        (merchants["Quarter"] == selected_quarter)
    ].copy()

    # Aggregate state-wise transactions
    state_transactions = (
        map_transactions.groupby("State", as_index=False)
        ["Transaction_Count"].sum()
    )

    # Combine datasets
    map_data = state_transactions.merge(
        map_users[["State", "Registered_Users"]],
        on="State",
        how="left",
        validate="one_to_one"
    )

    map_data = map_data.merge(
        map_merchants[["State", "Registered_Merchants"]],
        on="State",
        how="left",
        validate="one_to_one"
    )

    # Calculate additional business metrics
    map_data["Transactions_Per_User"] = (
        map_data["Transaction_Count"] /
        map_data["Registered_Users"].replace(0, np.nan)
    ).round(2)

    map_data["Users_Per_Merchant"] = (
        map_data["Registered_Users"] /
        map_data["Registered_Merchants"].replace(0, np.nan)
    ).round(2)

    # Standardise geographical names
    def normalise_state(name):

        name = str(name).lower().strip()

        name = name.replace("&", "and")
        name = name.replace("-", " ")

        name = " ".join(name.split())

        aliases = {
            "orissa": "odisha",
            "pondicherry": "puducherry",
            "nct of delhi": "delhi",
            "new delhi": "delhi",
            "uttaranchal": "uttarakhand"
        }

        return aliases.get(name, name)

    # Create matching identifiers
    map_data["State_Key"] = (
        map_data["State"].apply(normalise_state)
    )

    for feature in india_geojson["features"]:

        feature["properties"]["State_Key"] = normalise_state(
            feature["properties"]["name"]
        )

    # Verify geographical matching
    geo_states = {
        feature["properties"]["State_Key"]
        for feature in india_geojson["features"]
    }

    unmatched_states = map_data[
        ~map_data["State_Key"].isin(geo_states)
    ]["State"].tolist()

    if unmatched_states:
        st.warning(
            "Unmatched states: " + ", ".join(unmatched_states)
        )

    # Map metric selection
    metric_options = {
        "Total Transactions": "Transaction_Count",
        "Registered Users": "Registered_Users",
        "Registered Merchants": "Registered_Merchants",
        "Transactions per User": "Transactions_Per_User",
        "Users per Merchant": "Users_Per_Merchant"
    }

    selected_metric = st.selectbox(
        "Explore geographical performance by",
        list(metric_options.keys()),
        key="india_map_metric"
    )

    metric_column = metric_options[selected_metric]

    # Calculate state rankings
    map_data["Rank"] = (
        map_data[metric_column]
        .rank(method="min", ascending=False)
        .astype("Int64")
    )

    # Create map and ranking layout
    map_col, ranking_col = st.columns([1.55, 1], gap="medium")  

    with map_col:

        india_map = px.choropleth(
            map_data,
            geojson=india_geojson,
            locations="State_Key",
            featureidkey="properties.State_Key",
            color=metric_column,

             color_continuous_scale=[
                "#F1EAF9",
                "#E0D1F3",
                "#C4A9E8",
                "#A47AD7",
                "#8051C2",
                "#5F259F",
                "#391368"
            ],

            custom_data=[
                "State",
                "Transaction_Count",
                "Registered_Users",
                "Registered_Merchants",
                "Transactions_Per_User",
                "Users_Per_Merchant",
                "Rank"
            ]
        )

        # Custom hover information
        india_map.update_traces(

            marker_line_color="white",
            marker_line_width=1,

            hovertemplate=(
                "<b>%{customdata[0]}</b><br><br>"
                "National Rank: %{customdata[6]}<br>"
                "Transactions: %{customdata[1]:,.0f}<br>"
                "Registered Users: %{customdata[2]:,.0f}<br>"
                "Registered Merchants: %{customdata[3]:,.0f}<br>"
                "Transactions/User: %{customdata[4]:.2f}<br>"
                "Users/Merchant: %{customdata[5]:.2f}"
                "<extra></extra>"
            )
        )

        # Configure map appearance
        india_map.update_geos(
            fitbounds="locations",
            visible=False,
            projection_type="mercator",
            bgcolor="rgba(0,0,0,0)"
        )

        map_maximum = map_data[metric_column].max()

        map_ticks = np.linspace(
            0,
            map_maximum,
            6
        )

        if metric_column in [

            "Transactions_Per_User",

            "Users_Per_Merchant"

        ]:

            map_tick_labels = [

                f"{value:.1f}"

                for value in map_ticks
            ]

        else:

            map_tick_labels = [

                format_number(value)

                for value in map_ticks
            ]

        india_map.update_layout(

            height=540,

            margin=dict(

                l=5,

                r=10,

                t=15,

                b=10
            ),

            paper_bgcolor="#FFFFFF",

            coloraxis_cmin=0,

            coloraxis_cmax=max(map_maximum, 1),

            coloraxis_colorbar=dict(

                title="",

                thickness=12,

                len=0.65,

                outlinewidth=0,

                tickmode="array",

                tickvals=map_ticks,

                ticktext=map_tick_labels,

                tickfont=dict(

                    size=11,

                    color="#667085"
                )
            ),

            hoverlabel=dict(

                bgcolor="#FFFFFF",

                font_size=13,

                font_color="#302044",

                bordercolor="#E5DAF2"
            )
        )

        st.plotly_chart(
            india_map,
            use_container_width=True,
            config={
                "scrollZoom": False,
                "displaylogo": False
            }
        )

        st.caption(
            "Map: India Map Hub, based on DataMeet India "
            "community data (CC BY 4.0) and Natural Earth."
        )

    # ============================================================
    # TOP 10 STATES RANKING
    # ============================================================

    with ranking_col:

        st.markdown("#### Top 10 States & UTs")

        top_states = (
            map_data.nlargest(10, metric_column)
            .sort_values(metric_column, ascending=True)
            .copy()
        )

        if metric_column in [
            "Transactions_Per_User",
            "Users_Per_Merchant"
        ]:

            top_states["Display_Value"] = (
                top_states[metric_column]
                .apply(lambda x: f"{x:.2f}")
            )

        else:

            top_states["Display_Value"] = (
                top_states[metric_column]
                .apply(format_number)
            )

        ranking_fig = go.Figure()

        ranking_fig.add_trace(
            go.Bar(
                x=top_states[metric_column],
                y=top_states["State"],
                orientation="h",

                marker=dict(
                    color=top_states[metric_column],
                    colorscale=[
                        "#C4B5FD",
                        "#9062E0",
                        "#6739B7",
                        "#482080"
                    ]
                ),

                text=top_states["Display_Value"],
                textposition="outside",
                cliponaxis=False,

                hovertemplate=(
                    "<b>%{y}</b><br>"
                    "%{text}<extra></extra>"
                )
            )
        )

        ranking_fig.update_layout(

            height=480,

            template="plotly_white",

            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",

            margin=dict(l=5, r=75, t=15, b=20),

            showlegend=False,

            bargap=0.42,

            font=dict(
                color="#241342",
                size=12
            )
        )

        ranking_fig.update_xaxes(
            visible=False
        )

        ranking_fig.update_yaxes(
            showgrid=False,
            automargin=True
        )

        st.plotly_chart(
            ranking_fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    # Geographical data verification
    with st.expander("Geographical Data Verification"):

        st.write(
            "States and UTs in dataset:",
            map_data["State_Key"].nunique()
        )

        st.write(
            "States and UTs in GeoJSON:",
            len(geo_states)
        )

        st.write(
            "Successfully matched:",
            map_data["State_Key"].isin(geo_states).sum()
        )

        st.write("Unmatched states:", unmatched_states)
# Transaction category distribution

    st.markdown(
        '<div class="section-title">'
        'Transaction Category Distribution</div>',
        unsafe_allow_html=True
    )

    category_data = (
        filtered_transactions
        .groupby("Transaction_Type", as_index=False)
        ["Transaction_Count"]
        .sum()
        .sort_values(
            by="Transaction_Count",
            ascending=False
        )
    )

    chart_col, table_col = st.columns([1.2, 1])

    with chart_col:

        fig = px.pie(
            category_data,
            names="Transaction_Type",
            values="Transaction_Count",
            hole=0.65,
            color_discrete_sequence=[
                "#6739B7",
                "#10B981",
                "#F59E0B",
                "#3B82F6"
            ]
        )

        fig.update_traces(
            textinfo="percent+label",
            textposition="outside",
            marker=dict(
                line=dict(color="white", width=3)
            )
        )

        fig.update_layout(
            height=400,
            showlegend=False,
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#241342"),
            margin=dict(l=40, r=40, t=40, b=40),

            annotations=[
                dict(
                    text=(
                        f"<b>{format_number(total_transactions)}</b>"
                        "<br>Transactions"
                    ),
                    x=0.5,
                    y=0.5,
                    showarrow=False,
                    font=dict(size=18, color="#6739B7")
                )
            ]
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with table_col:

        category_data["Contribution (%)"] = (
            category_data["Transaction_Count"] /
            total_transactions * 100
        ).round(2) if total_transactions > 0 else np.nan

        category_data["Transactions"] = (
            category_data["Transaction_Count"]
            .apply(format_number)
        )

        st.dataframe(
            category_data[[
                "Transaction_Type",
                "Transactions",
                "Contribution (%)"
            ]],
            hide_index=True,
            use_container_width=True
        )


# ============================================================
# OTHER DASHBOARD PAGES
# ============================================================
# ============================================================
# MARKET INTELLIGENCE
# ============================================================

elif page == "Market Intelligence":

    st.markdown(
        '<div class="dashboard-title">Market Intelligence</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Evaluate market performance, identify merchant coverage "
        "gaps and discover expansion opportunities across India."
    )

    st.divider()

    # ========================================================
    # PREPARE STATE LEVEL DATA
    # ========================================================

    state_transactions = transactions[
        (transactions["Year"] == selected_year) &
        (transactions["Quarter"] == selected_quarter)
    ].copy()

    state_users = users[
        (users["Year"] == selected_year) &
        (users["Quarter"] == selected_quarter)
    ].copy()

    state_merchants = merchants[
        (merchants["Year"] == selected_year) &
        (merchants["Quarter"] == selected_quarter)
    ].copy()

    # Aggregate transactions by state

    state_transactions = (
        state_transactions
        .groupby("State", as_index=False)
        ["Transaction_Count"]
        .sum()
    )

    # Aggregate registered users

    state_users = (
        state_users
        .groupby("State", as_index=False)
        ["Registered_Users"]
        .sum()
    )

    # Aggregate registered merchants

    state_merchants = (
        state_merchants
        .groupby("State", as_index=False)
        ["Registered_Merchants"]
        .sum()
    )

    # Combine all three datasets

    market_data = (
        state_transactions
        .merge(
            state_users,
            on="State",
            how="outer",
            validate="one_to_one"
        )
        .merge(
            state_merchants,
            on="State",
            how="outer",
            validate="one_to_one"
        )
    )

    # Validate market data

    required_columns = [
        "Transaction_Count",
        "Registered_Users",
        "Registered_Merchants"
    ]

    if (
        len(market_data) != 36
        or market_data[required_columns].isna().any().any()
    ):
        st.warning(
            "Incomplete state-level data for the selected quarter."
        )
        st.stop()

    # ========================================================
    # FEATURE ENGINEERING
    # ========================================================

    market_data["Transactions_Per_User"] = (
        market_data["Transaction_Count"] /
        market_data["Registered_Users"].replace(0, np.nan)
    )

    market_data["Users_Per_Merchant"] = (
        market_data["Registered_Users"] /
        market_data["Registered_Merchants"].replace(0, np.nan)
    )

    market_data["Transactions_Per_Merchant"] = (
        market_data["Transaction_Count"] /
        market_data["Registered_Merchants"].replace(0, np.nan)
    )

    market_data["Merchants_Per_1000_Users"] = (
        market_data["Registered_Merchants"] /
        market_data["Registered_Users"].replace(0, np.nan)
    ) * 1000

    market_data["Transaction_Share"] = (
        market_data["Transaction_Count"] /
        market_data["Transaction_Count"].sum()
    ) * 100

    # ========================================================
    # NATIONAL BENCHMARKS
    # ========================================================

    national_transactions = market_data[
        "Transaction_Count"
    ].sum()

    national_users = market_data[
        "Registered_Users"
    ].sum()

    national_merchants = market_data[
        "Registered_Merchants"
    ].sum()

    national_tpu = (
        national_transactions / national_users
    )

    national_upm = (
        national_users / national_merchants
    )

    national_merchant_density = (
        national_merchants / national_users
    ) * 1000

    # ========================================================
    # MERCHANT COVERAGE GAP
    # ========================================================

    market_data["Merchant_Gap_Pct"] = (
        (
            market_data["Users_Per_Merchant"] /
            national_upm
        ) - 1
    ) * 100

    market_data["Required_Merchants"] = np.ceil(
        market_data["Registered_Users"] /
        national_upm
    )

    market_data["Additional_Merchants"] = (
        market_data["Required_Merchants"] -
        market_data["Registered_Merchants"]
    ).clip(lower=0).astype(int)

    # ========================================================
    # MARKET CLASSIFICATION
    # ========================================================

    market_data["Coverage_Status"] = np.where(
        market_data["Merchants_Per_1000_Users"]
        < national_merchant_density,
        "Below Benchmark",
        "At or Above Benchmark"
    )

    market_data["Engagement_Status"] = np.where(
        market_data["Transactions_Per_User"] >= national_tpu,
        "High Engagement",
        "Low Engagement"
    )

    # ========================================================
    # MARKET INTELLIGENCE KPI CARDS
    # ========================================================

    st.markdown(
        '<div class="section-title">Market Overview</div>',
        unsafe_allow_html=True
    )

    st.caption(
        f"National market comparison • Q{selected_quarter} "
        f"{selected_year} • All 36 States and UTs"
    )

    underserved_states = (
        market_data["Coverage_Status"] == "Below Benchmark"
    ).sum()

    high_opportunity_states = (
        (
            market_data["Coverage_Status"]
            == "Below Benchmark"
        ) &
        (
            market_data["Engagement_Status"]
            == "High Engagement"
        )
    ).sum()

    total_merchant_gap = market_data[
        "Additional_Merchants"
    ].sum()

    m1, m2, m3, m4 = st.columns(4)

    with m1:
        st.metric(
            "Markets Analysed",
            market_data["State"].nunique(),
            help="Total states and union territories analysed."
        )

    with m2:
        st.metric(
            "Below-Benchmark Markets",
            int(underserved_states),
            help=(
                "Markets with fewer registered merchants "
                "per 1,000 users than the national benchmark."
            )
        )

    with m3:
        st.metric(
            "High-Potential Markets",
            int(high_opportunity_states),
            help=(
                "Markets with high transaction activity "
                "and below-benchmark merchant coverage."
            )
        )

    with m4:
        st.metric(
            "Estimated Merchant Gap",
            format_number(total_merchant_gap),
            help=(
                "Estimated additional registered merchants "
                "needed to match national merchant density."
            )
        )

    st.write("")

    # ========================================================
    # DYNAMIC MARKET INSIGHT
    # ========================================================

    st.markdown(
        f"""
        <div class="insight-box">
        <b>💡 Market Intelligence Summary</b><br><br>

        During Q{selected_quarter} {selected_year},
        <b>{int(underserved_states)} out of 36 markets</b>
        recorded merchant coverage below the national benchmark.

        Among these,
        <b>{int(high_opportunity_states)} markets</b>
        demonstrated above-average or equal transaction
        activity per registered user, making them potential
        candidates for merchant expansion.

        Approximately
        <b>{format_number(total_merchant_gap)}</b>
        additional registered merchants would be required
        to bring all below-benchmark markets up to the
        current national merchant density.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.caption(
        "Merchant gaps are benchmark-based estimates. "
        "Actual expansion decisions require local demand, "
        "merchant activity and acquisition cost analysis."
    )

    st.divider()
        # ========================================================
    # STATE VS NATIONAL BENCHMARK COMPARISON
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'State vs National Benchmark</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Compare individual markets against national performance "
        "and identify potential expansion opportunities."
    )

    # State selection

    state_options = sorted(
        market_data["State"].unique().tolist()
    )

    if selected_state == "All India":

        comparison_state = st.selectbox(
            "Select a State or Union Territory",
            state_options,
            index=state_options.index(
                market_data.loc[
                    market_data["Additional_Merchants"].idxmax(),
                    "State"
                ]
            ),
            key="benchmark_state_selector"
        )

    else:

        comparison_state = selected_state

        st.markdown(
            f"**Selected Market — {comparison_state}**"
        )

    # Extract selected state data

    state_record = market_data[
        market_data["State"] == comparison_state
    ].iloc[0]

    state_tpu = state_record["Transactions_Per_User"]

    state_upm = state_record["Users_Per_Merchant"]

    state_density = state_record["Merchants_Per_1000_Users"]

    state_gap = int(
        state_record["Additional_Merchants"]
    )

    state_share = state_record["Transaction_Share"]

    # ========================================================
    # CALCULATE BENCHMARK DIFFERENCES
    # ========================================================

    tpu_difference = (
        (state_tpu / national_tpu) - 1
    ) * 100

    upm_difference = (
        (state_upm / national_upm) - 1
    ) * 100

    density_difference = (
        (state_density / national_merchant_density) - 1
    ) * 100

    # ========================================================
    # BENCHMARK KPI CARDS
    # ========================================================

    b1, b2, b3, b4 = st.columns(4)

    with b1:

        st.metric(
            "Transactions per User",
            f"{state_tpu:.2f}",
            delta=f"{tpu_difference:+.2f}% vs India",
            help=(
                "Quarterly transaction count divided "
                "by registered users."
            )
        )

    with b2:

        st.metric(
            "Users per Merchant",
            f"{state_upm:.2f}",
            delta=f"{upm_difference:+.2f}% vs India",
            delta_color="inverse",
            help=(
                "A higher ratio may indicate relatively "
                "lower merchant availability."
            )
        )

    with b3:

        st.metric(
            "Merchants per 1,000 Users",
            f"{state_density:.2f}",
            delta=f"{density_difference:+.2f}% vs India",
            help=(
                "Number of registered merchants "
                "per 1,000 registered users."
            )
        )

    with b4:

        st.metric(
            "Estimated Merchant Gap",
            format_number(state_gap),
            help=(
                "Additional registered merchants needed "
                "to reach national merchant density."
            )
        )

    st.write("")

    # ========================================================
    # INTERACTIVE BENCHMARK BAR CHART
    # ========================================================

    benchmark_metrics = {
        "Transactions per User": (
            "Transactions_Per_User",
            national_tpu
        ),

        "Users per Merchant": (
            "Users_Per_Merchant",
            national_upm
        ),

        "Merchants per 1,000 Users": (
            "Merchants_Per_1000_Users",
            national_merchant_density
        )
    }

    benchmark_metric = st.selectbox(
        "Select Benchmark Metric",
        list(benchmark_metrics.keys()),
        key="benchmark_metric_selector"
    )

    benchmark_column, national_value = (
        benchmark_metrics[benchmark_metric]
    )

    state_value = state_record[benchmark_column]

    fig_benchmark = go.Figure()

    fig_benchmark.add_trace(
        go.Bar(
            x=[comparison_state, "National Benchmark"],

            y=[state_value, national_value],

            marker=dict(
                color=["#6739B7", "#14B8A6"]
            ),

            text=[
                f"{state_value:,.2f}",
                f"{national_value:,.2f}"
            ],

            textposition="outside",

            textfont=dict(
                size=16,
                color="#28243D"
            ),

            width=0.45,

            hovertemplate=(
                "<b>%{x}</b><br>"
                + benchmark_metric
                + ": %{y:,.2f}"
                + "<extra></extra>"
            )
        )
    )

    fig_benchmark.update_layout(

        title=dict(
            text=(
                f"{comparison_state} vs India"
                f" | {benchmark_metric}"
            ),
            font=dict(
                size=18,
                color="#28243D"
            )
        ),

        template="plotly_white",

        height=400,

        showlegend=False,

        paper_bgcolor="white",

        plot_bgcolor="white",

        margin=dict(
            l=20,
            r=30,
            t=70,
            b=40
        ),

        font=dict(
            family="Arial",
            size=13,
            color="#475569"
        )
    )

    fig_benchmark.update_xaxes(
        showgrid=False,
        tickfont=dict(size=14)
    )

    fig_benchmark.update_yaxes(
        title=benchmark_metric,
        showgrid=True,
        gridcolor="#EEF0F5",
        zeroline=False,
        range=[
            0,
            max(state_value, national_value) * 1.25
        ]
    )

    st.plotly_chart(
        fig_benchmark,
        width="stretch",
        key="state_national_benchmark_chart",
        config={
            "displaylogo": False
        }
    )

    # ========================================================
    # DYNAMIC BUSINESS RECOMMENDATIONS
    # ========================================================

    if (
        state_tpu >= national_tpu
        and state_density < national_merchant_density
    ):

        recommendation_title = (
            "High-Priority Expansion Candidate"
        )

        recommendation_text = (
            f"{comparison_state} demonstrates "
            f"{abs(tpu_difference):.2f}% higher or equal "
            "transaction activity per registered user, while "
            "merchant density is "
            f"{abs(density_difference):.2f}% below "
            "the national benchmark."
        )

        recommendation_action = (
            "Prioritise district-level merchant acquisition "
            "research and evaluate targeted onboarding campaigns."
        )

    elif (
        state_tpu >= national_tpu
        and state_density >= national_merchant_density
    ):

        recommendation_title = (
            "Strong Existing Market"
        )

        recommendation_text = (
            f"{comparison_state} meets or exceeds national "
            "benchmarks for both transaction activity "
            "and merchant density."
        )

        recommendation_action = (
            "Focus on merchant retention, repeat usage "
            "and increasing transaction frequency."
        )

    elif (
        state_tpu < national_tpu
        and state_density < national_merchant_density
    ):

        recommendation_title = (
            "Market Development Opportunity"
        )

        recommendation_text = (
            f"{comparison_state} records lower transaction "
            "activity and merchant density than national "
            "benchmarks."
        )

        recommendation_action = (
            "Investigate adoption barriers and test small-scale "
            "merchant onboarding and user activation campaigns."
        )

    else:

        recommendation_title = (
            "User Activation Opportunity"
        )

        recommendation_text = (
            f"{comparison_state} meets the national merchant "
            "density benchmark but records lower transaction "
            "activity per registered user."
        )

        recommendation_action = (
            "Investigate low engagement and prioritise "
            "user reactivation before large-scale "
            "merchant expansion."
        )

    st.markdown(
        f"""
        <div class="insight-box">

        <b>🎯 Strategic Recommendation —
        {recommendation_title}</b>

        <br><br>

        {recommendation_text}

        <br><br>

        <b>Recommended Action</b><br>

        {recommendation_action}

        <br><br>

        <b>National Transaction Share</b>
        — {state_share:.2f}%

        <br>

        <b>Estimated Additional Merchants</b>
        — {state_gap:,}

        </div>
        """,
        unsafe_allow_html=True
    )

    st.caption(
        "Recommendations are based on relative market indicators. "
        "Registered users and merchants may include inactive accounts."
    )

    st.divider()
       # ========================================================
    # FOUR QUADRANT MARKET SEGMENTATION
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'Market Segmentation Matrix</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Identify expansion, retention and activation "
        "opportunities across Indian markets."
    )

    # ========================================================
    # CLASSIFY MARKETS INTO FOUR SEGMENTS
    # ========================================================

    conditions = [

        (
            (market_data["Transactions_Per_User"] >= national_tpu)
            &
            (market_data["Merchants_Per_1000_Users"]
             < national_merchant_density)
        ),

        (
            (market_data["Transactions_Per_User"] >= national_tpu)
            &
            (market_data["Merchants_Per_1000_Users"]
             >= national_merchant_density)
        ),

        (
            (market_data["Transactions_Per_User"] < national_tpu)
            &
            (market_data["Merchants_Per_1000_Users"]
             < national_merchant_density)
        ),

        (
            (market_data["Transactions_Per_User"] < national_tpu)
            &
            (market_data["Merchants_Per_1000_Users"]
             >= national_merchant_density)
        )
    ]

    segment_names = [
        "Expansion Priority",
        "Mature Market",
        "Market Development",
        "User Activation"
    ]

    market_data["Market_Segment"] = np.select(
        conditions,
        segment_names,
        default="Unclassified"
    )

    # Segment colours

    segment_colors = {
        "Expansion Priority": "#6739B7",
        "Mature Market": "#10B981",
        "Market Development": "#F59E0B",
        "User Activation": "#3B82F6"
    }

    # ========================================================
    # SEGMENT DISTRIBUTION CARDS
    # ========================================================

    segment_counts = (
        market_data["Market_Segment"]
        .value_counts()
    )

    s1, s2, s3, s4 = st.columns(4)

    with s1:

        st.metric(
            "🟣 Expansion Priority",
            int(segment_counts.get("Expansion Priority", 0))
        )

    with s2:

        st.metric(
            "🟢 Mature Markets",
            int(segment_counts.get("Mature Market", 0))
        )

    with s3:

        st.metric(
            "🟠 Market Development",
            int(segment_counts.get("Market Development", 0))
        )

    with s4:

        st.metric(
            "🔵 User Activation",
            int(segment_counts.get("User Activation", 0))
        )

    st.write("")

    # ========================================================
    # INTERACTIVE CHART CONTROLS
    # ========================================================

    control1, control2 = st.columns([1, 2])

    with control1:

        bubble_selection = st.selectbox(
            "Bubble Size",
            [
                "Total Transactions",
                "Registered Users",
                "Registered Merchants"
            ],
            key="market_bubble_size"
        )

    with control2:

        selected_segments = st.multiselect(
            "Filter Market Segments",
            options=segment_names,
            default=segment_names,
            key="market_segment_filter"
        )

    bubble_options = {
        "Total Transactions": "Transaction_Count",
        "Registered Users": "Registered_Users",
        "Registered Merchants": "Registered_Merchants"
    }

    bubble_column = bubble_options[bubble_selection]

    # Filter selected market segments

    bubble_data = market_data[
        market_data["Market_Segment"].isin(selected_segments)
    ].copy()

    # ========================================================
    # CREATE FOUR QUADRANT BUBBLE CHART
    # ========================================================

    if not bubble_data.empty:

        fig_quadrant = go.Figure()

        # Maintain consistent bubble sizes across filters

        maximum_size = market_data[bubble_column].max()

        size_reference = (
            2 * maximum_size / (65 ** 2)
            if maximum_size > 0
            else 1
        )

        # Create separate traces for each segment

        for segment in segment_names:

            segment_data = bubble_data[
                bubble_data["Market_Segment"] == segment
            ]

            if segment_data.empty:
                continue

            fig_quadrant.add_trace(

                go.Scatter(

                    x=segment_data[
                        "Merchants_Per_1000_Users"
                    ],

                    y=segment_data[
                        "Transactions_Per_User"
                    ],

                    mode="markers",

                    name=segment,

                    marker=dict(

                        size=segment_data[bubble_column],

                        sizemode="area",

                        sizeref=size_reference,

                        sizemin=5,

                        color=segment_colors[segment],

                        opacity=0.78,

                        line=dict(
                            width=1.2,
                            color="white"
                        )
                    ),

                    customdata=segment_data[
                        [
                            "State",
                            "Transaction_Count",
                            "Registered_Users",
                            "Registered_Merchants",
                            "Additional_Merchants",
                            "Market_Segment",
                            "Transaction_Share"
                        ]
                    ].to_numpy(),

                    hovertemplate=(

                        "<b>%{customdata[0]}</b><br><br>"

                        "Segment: %{customdata[5]}<br>"

                        "Transactions: %{customdata[1]:,.0f}<br>"

                        "Registered Users: "
                        "%{customdata[2]:,.0f}<br>"

                        "Registered Merchants: "
                        "%{customdata[3]:,.0f}<br>"

                        "Transactions per User: %{y:.2f}<br>"

                        "Merchants per 1,000 Users: "
                        "%{x:.2f}<br>"

                        "Estimated Merchant Gap: "
                        "%{customdata[4]:,.0f}<br>"

                        "Transaction Share: "
                        "%{customdata[6]:.2f}%"

                        "<extra></extra>"
                    )
                )
            )

        # ====================================================
        # NATIONAL BENCHMARK LINES
        # ====================================================

        fig_quadrant.add_vline(

            x=national_merchant_density,

            line_width=1.8,

            line_dash="dash",

            line_color="#64748B",

            annotation_text=(
                f"India: {national_merchant_density:.1f}"
            ),

            annotation_position="top right",

            annotation_font_color="#475569"
        )

        fig_quadrant.add_hline(

            y=national_tpu,

            line_width=1.8,

            line_dash="dash",

            line_color="#64748B",

            annotation_text=(
                f"India: {national_tpu:.1f}"
            ),

            annotation_position="bottom right",

            annotation_font_color="#475569"
        )

        # ====================================================
        # HIGHLIGHT SELECTED STATE
        # ====================================================

        highlight_data = bubble_data[
            bubble_data["State"] == comparison_state
        ]

        if not highlight_data.empty:

            fig_quadrant.add_trace(

                go.Scatter(

                    x=highlight_data[
                        "Merchants_Per_1000_Users"
                    ],

                    y=highlight_data[
                        "Transactions_Per_User"
                    ],

                    mode="markers+text",

                    text=highlight_data["State"],

                    textposition="top center",

                    textfont=dict(
                        size=13,
                        color="#28243D"
                    ),

                    marker=dict(

                        size=highlight_data[bubble_column],

                        sizemode="area",

                        sizeref=size_reference,

                        sizemin=8,

                        color="rgba(0,0,0,0)",

                        line=dict(
                            width=2.5,
                            color="#28243D"
                        )
                    ),

                    showlegend=False,

                    hoverinfo="skip"
                )
            )

        # ====================================================
        # CHART LAYOUT AND DESIGN
        # ====================================================

        fig_quadrant.update_layout(

            title=dict(

                text=(
                    f"Market Opportunity Matrix"
                    f" | Q{selected_quarter} {selected_year}"
                ),

                font=dict(
                    size=20,
                    color="#28243D"
                )
            ),

            template="plotly_white",

            height=650,

            paper_bgcolor="white",

            plot_bgcolor="white",

            hovermode="closest",

            margin=dict(
                l=30,
                r=40,
                t=110,
                b=70
            ),

            legend=dict(

                orientation="h",

                yanchor="bottom",

                y=1.02,

                xanchor="center",

                x=0.5,

                title_text="",

                font=dict(size=12)
            ),

            font=dict(
                family="Arial",
                size=13,
                color="#475569"
            )
        )

        # Fix axis ranges across segment filters

        x_max = max(
            market_data["Merchants_Per_1000_Users"].max(),
            national_merchant_density
        )

        y_max = max(
            market_data["Transactions_Per_User"].max(),
            national_tpu
        )

        fig_quadrant.update_xaxes(

            title="Merchant Coverage — Merchants per 1,000 Users",

            showgrid=True,

            gridcolor="#EEF0F5",

            zeroline=False,

            range=[0, x_max * 1.15]
        )

        fig_quadrant.update_yaxes(

            title="User Engagement — Transactions per User",

            showgrid=True,

            gridcolor="#EEF0F5",

            zeroline=False,

            range=[0, y_max * 1.15]
        )

        st.plotly_chart(
            fig_quadrant,
            width="stretch",
            key="market_quadrant_chart",
            config={
                "displaylogo": False
            }
        )

        st.caption(
            "Bubble size represents the selected metric. "
            "Very small bubbles are enlarged for visibility. "
            "Dashed lines represent national benchmarks. "
            "The outlined bubble represents the selected market."
        )

    else:

        st.warning(
            "Please select at least one market segment "
            "containing available states."
        )

    # ========================================================
    # AUTOMATED EXPANSION INSIGHTS
    # ========================================================

    expansion_markets = market_data[
        market_data["Market_Segment"] == "Expansion Priority"
    ].copy()

    expansion_markets = expansion_markets.sort_values(
        "Additional_Merchants",
        ascending=False
    )

    expansion_gap = expansion_markets[
        "Additional_Merchants"
    ].sum()

    expansion_share = expansion_markets[
        "Transaction_Share"
    ].sum()

    top_expansion_states = ", ".join(
        expansion_markets["State"].head(3).tolist()
    )

    if not expansion_markets.empty:

        st.markdown(
            f"""
            <div class="insight-box">

            <b>🎯 Expansion Opportunity</b>

            <br><br>

            <b>{len(expansion_markets)} markets</b>
            demonstrate strong transaction activity alongside
            below-benchmark merchant coverage.

            Together, these markets contribute
            <b>{expansion_share:.2f}%</b>
            of national transactions.

            <br><br>

            Their combined estimated merchant gap is
            <b>{expansion_gap:,.0f} merchants</b>.

            <br><br>

            <b>Largest estimated expansion gaps</b><br>

            {top_expansion_states}

            <br><br>

            These markets should be prioritised for
            district-level opportunity assessment.

            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.info(
            "No markets meet the expansion priority "
            "criteria for this quarter."
        )

    # ========================================================
    # EXPANDABLE SEGMENT DETAILS
    # ========================================================

    with st.expander("View Detailed Market Classification"):

        segment_table = market_data[
            [
                "State",
                "Market_Segment",
                "Transactions_Per_User",
                "Merchants_Per_1000_Users",
                "Transaction_Share",
                "Additional_Merchants"
            ]
        ].copy()

        segment_table = segment_table.sort_values(
            "Additional_Merchants",
            ascending=False
        )

        segment_table = segment_table.rename(
            columns={

                "Market_Segment": "Market Segment",

                "Transactions_Per_User":
                    "Transactions per User",

                "Merchants_Per_1000_Users":
                    "Merchants per 1,000 Users",

                "Transaction_Share":
                    "Transaction Share (%)",

                "Additional_Merchants":
                    "Estimated Merchant Gap"
            }
        )

        st.dataframe(
            segment_table.round(2),
            width="stretch",
            hide_index=True
        )

        st.download_button(

            label="Download Market Segmentation CSV",

            data=segment_table.to_csv(
                index=False
            ).encode("utf-8"),

            file_name=(
                f"Market_Segmentation_"
                f"Q{selected_quarter}_{selected_year}.csv"
            ),

            mime="text/csv",

            key="download_market_segmentation"
        )

    st.divider()
      # ========================================================
    # MERCHANT EXPANSION GAP RANKING
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'Merchant Expansion Gap Ranking</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Identify markets with the largest merchant coverage "
        "shortfalls relative to the national benchmark."
    )

    # ========================================================
    # PREPARE EXPANSION DATA
    # ========================================================

    gap_data = market_data.copy()

    # Calculate relative merchant coverage shortfall

    gap_data["Coverage_Shortfall_Pct"] = (
        (
            national_merchant_density -
            gap_data["Merchants_Per_1000_Users"]
        ) / national_merchant_density
    ) * 100

    gap_data["Coverage_Shortfall_Pct"] = (
        gap_data["Coverage_Shortfall_Pct"]
        .clip(lower=0)
    )

    # Keep only markets with positive merchant gaps

    gap_data = gap_data[
        gap_data["Additional_Merchants"] > 0
    ].copy()

    # Calculate contribution to national merchant gap

    total_expansion_gap = gap_data[
        "Additional_Merchants"
    ].sum()

    if total_expansion_gap > 0:

        gap_data["Gap_Contribution_Pct"] = (
            gap_data["Additional_Merchants"] /
            total_expansion_gap
        ) * 100

    else:

        gap_data["Gap_Contribution_Pct"] = 0.0

    # ========================================================
    # INTERACTIVE FILTERS
    # ========================================================

    rank_col1, rank_col2, rank_col3 = st.columns(
        [2, 2, 1]
    )

    with rank_col1:

        ranking_method = st.selectbox(

            "Rank Markets By",

            [
                "Absolute Merchant Gap",
                "Relative Coverage Shortfall (%)"
            ],

            key="merchant_gap_ranking_method"
        )

    with rank_col2:

        ranking_segment = st.selectbox(

            "Market Segment",

            [
                "All Underserved Markets",
                "Expansion Priority",
                "Market Development"
            ],

            key="merchant_gap_segment"
        )

    with rank_col3:

        ranking_limit = st.selectbox(

            "Show Top",

            [5, 10, 15, 20, "All"],

            index=1,

            key="merchant_gap_limit"
        )

    # ========================================================
    # APPLY FILTERS
    # ========================================================

    filtered_gap = gap_data.copy()

    if ranking_segment != "All Underserved Markets":

        filtered_gap = filtered_gap[
            filtered_gap["Market_Segment"] == ranking_segment
        ].copy()

    if ranking_method == "Absolute Merchant Gap":

        ranking_column = "Additional_Merchants"

        ranking_title = "Additional Merchants Required"

    else:

        ranking_column = "Coverage_Shortfall_Pct"

        ranking_title = "Merchant Coverage Shortfall (%)"

    filtered_gap = filtered_gap.sort_values(

        by=[ranking_column, "State"],

        ascending=[False, True]

    ).reset_index(drop=True)

    filtered_gap["Rank"] = (
        filtered_gap.index + 1
    )

    if ranking_limit == "All":

        ranked_gap = filtered_gap.copy()

    else:

        ranked_gap = filtered_gap.head(
            int(ranking_limit)
        ).copy()

    # ========================================================
    # EXPANSION SUMMARY CARDS
    # ========================================================

    if not ranked_gap.empty:

        selected_gap_total = ranked_gap[
            "Additional_Merchants"
        ].sum()

        selected_gap_share = ranked_gap[
            "Gap_Contribution_Pct"
        ].sum()

        selected_user_base = ranked_gap[
            "Registered_Users"
        ].sum()

        selected_transaction_share = ranked_gap[
            "Transaction_Share"
        ].sum()

        g1, g2, g3, g4 = st.columns(4)

        with g1:

            st.metric(
                "Markets Displayed",
                len(ranked_gap)
            )

        with g2:

            st.metric(
                "Estimated Merchant Gap",
                format_number(selected_gap_total)
            )

        with g3:

            st.metric(
                "Share of National Gap",
                f"{selected_gap_share:.2f}%"
            )

        with g4:

            st.metric(
                "Registered User Base",
                format_number(selected_user_base)
            )

        st.write("")

        # ====================================================
        # INTERACTIVE HORIZONTAL BAR CHART
        # ====================================================

        chart_gap = ranked_gap.sort_values(
            ranking_column,
            ascending=True
        ).copy()

        # Assign colours according to market segment

        bar_colors = chart_gap[
            "Market_Segment"
        ].map(segment_colors)

        # Format chart labels

        if ranking_method == "Absolute Merchant Gap":

            chart_labels = chart_gap[
                ranking_column
            ].apply(format_number)

        else:

            chart_labels = chart_gap[
                ranking_column
            ].apply(lambda x: f"{x:.2f}%")

        fig_gap = go.Figure()

        fig_gap.add_trace(

            go.Bar(

                x=chart_gap[ranking_column],

                y=chart_gap["State"],

                orientation="h",

                marker=dict(

                    color=bar_colors,

                    line=dict(
                        width=0
                    )
                ),

                text=chart_labels,

                textposition="outside",

                cliponaxis=False,

                textfont=dict(
                    size=13,
                    color="#28243D"
                ),

                customdata=chart_gap[
                    [
                        "Rank",
                        "Market_Segment",
                        "Registered_Users",
                        "Registered_Merchants",
                        "Additional_Merchants",
                        "Coverage_Shortfall_Pct",
                        "Gap_Contribution_Pct",
                        "Transaction_Share",
                        "Transactions_Per_User"
                    ]
                ].to_numpy(),

                hovertemplate=(

                    "<b>%{y}</b><br><br>"

                    "Rank: %{customdata[0]}<br>"

                    "Segment: %{customdata[1]}<br>"

                    "Registered Users: "
                    "%{customdata[2]:,.0f}<br>"

                    "Existing Merchants: "
                    "%{customdata[3]:,.0f}<br>"

                    "Estimated Merchant Gap: "
                    "%{customdata[4]:,.0f}<br>"

                    "Coverage Shortfall: "
                    "%{customdata[5]:.2f}%<br>"

                    "National Gap Contribution: "
                    "%{customdata[6]:.2f}%<br>"

                    "Transaction Share: "
                    "%{customdata[7]:.2f}%<br>"

                    "Transactions per User: "
                    "%{customdata[8]:.2f}"

                    "<extra></extra>"
                )
            )
        )

        # ====================================================
        # CHART FORMATTING
        # ====================================================

        fig_gap.update_layout(

            title=dict(

                text=(
                    f"Top {len(ranked_gap)} Markets"
                    f" | {ranking_title}"
                ),

                font=dict(
                    size=19,
                    color="#28243D"
                )
            ),

            template="plotly_white",

            height=max(
                420,
                len(chart_gap) * 42 + 120
            ),

            showlegend=False,

            bargap=0.30,

            paper_bgcolor="white",

            plot_bgcolor="white",

            margin=dict(
                l=30,
                r=90,
                t=75,
                b=50
            ),

            font=dict(
                family="Arial",
                size=13,
                color="#475569"
            )
        )

        fig_gap.update_xaxes(

            title=ranking_title,

            showgrid=True,

            gridcolor="#EEF0F5",

            zeroline=False,

            range=[
                0,
                chart_gap[ranking_column].max() * 1.25
            ],

            ticksuffix=(
                "%"
                if ranking_column == "Coverage_Shortfall_Pct"
                else ""
            )
        )

        fig_gap.update_yaxes(

            title="",

            showgrid=False,

            automargin=True,

            tickfont=dict(size=13)
        )

        st.plotly_chart(

            fig_gap,

            width="stretch",

            key="merchant_gap_ranking_chart",

            config={
                "displaylogo": False
            }
        )

        st.caption(
            "🟣 Expansion Priority     |     "
            "🟠 Market Development"
        )

        # ====================================================
        # AUTOMATED BUSINESS INSIGHTS
        # ====================================================

        leading_market = ranked_gap.iloc[0]

        leading_state = leading_market["State"]

        leading_gap = leading_market[
            "Additional_Merchants"
        ]

        leading_shortfall = leading_market[
            "Coverage_Shortfall_Pct"
        ]

        leading_segment = leading_market[
            "Market_Segment"
        ]

        top_three_markets = ", ".join(
            ranked_gap["State"].head(3).tolist()
        )

        st.markdown(
            f"""
            <div class="insight-box">

            <b>🎯 Merchant Expansion Intelligence</b>

            <br><br>

            The displayed <b>{len(ranked_gap)} markets</b>
            account for
            <b>{selected_gap_share:.2f}%</b>
            of the estimated national merchant gap
            and contribute
            <b>{selected_transaction_share:.2f}%</b>
            of national transactions.

            <br><br>

            <b>{leading_state}</b> ranks first under
            the selected ranking method, with an estimated
            gap of <b>{leading_gap:,.0f} merchants</b>
            and a merchant coverage shortfall of
            <b>{leading_shortfall:.2f}%</b>.

            <br><br>

            <b>Leading market segment</b>
            — {leading_segment}

            <br><br>

            <b>Markets to investigate first</b><br>

            {top_three_markets}

            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        # ====================================================
        # SELECTED STATE RANKING
        # ====================================================

        selected_rank_data = filtered_gap[
            filtered_gap["State"] == comparison_state
        ]

        if not selected_rank_data.empty:

            current_rank = int(
                selected_rank_data["Rank"].iloc[0]
            )

            current_gap = int(
                selected_rank_data[
                    "Additional_Merchants"
                ].iloc[0]
            )

            st.info(
                f"📍 {comparison_state} ranks "
                f"#{current_rank} out of "
                f"{len(filtered_gap)} eligible markets "
                f"under the selected ranking method, "
                f"with an estimated gap of "
                f"{current_gap:,} merchants."
            )

        elif comparison_state not in gap_data[
            "State"
        ].values:

            st.success(
                f"{comparison_state} meets or exceeds "
                "the national merchant density benchmark."
            )

        else:

            st.info(
                f"{comparison_state} belongs to a different "
                "market segment than the selected filter."
            )

        # ====================================================
        # DETAILED RANKING TABLE
        # ====================================================

        with st.expander(
            "View Detailed Merchant Expansion Rankings"
        ):

            ranking_table = filtered_gap[
                [
                    "Rank",
                    "State",
                    "Market_Segment",
                    "Registered_Users",
                    "Registered_Merchants",
                    "Required_Merchants",
                    "Additional_Merchants",
                    "Coverage_Shortfall_Pct",
                    "Gap_Contribution_Pct",
                    "Transaction_Share"
                ]
            ].copy()

            ranking_table = ranking_table.rename(
                columns={

                    "Market_Segment":
                        "Market Segment",

                    "Registered_Users":
                        "Registered Users",

                    "Registered_Merchants":
                        "Existing Merchants",

                    "Required_Merchants":
                        "Benchmark Merchants",

                    "Additional_Merchants":
                        "Estimated Merchant Gap",

                    "Coverage_Shortfall_Pct":
                        "Coverage Shortfall (%)",

                    "Gap_Contribution_Pct":
                        "National Gap Share (%)",

                    "Transaction_Share":
                        "Transaction Share (%)"
                }
            )

            st.dataframe(

                ranking_table.round(2),

                width="stretch",

                hide_index=True
            )

            st.download_button(

                label="Download Merchant Expansion Rankings",

                data=ranking_table.to_csv(
                    index=False
                ).encode("utf-8"),

                file_name=(
                    f"Merchant_Expansion_Ranking_"
                    f"Q{selected_quarter}_{selected_year}.csv"
                ),

                mime="text/csv",

                key="download_merchant_rankings"
            )

        st.caption(
            "Merchant gap estimates assume that underserved "
            "markets reach the current national merchant density. "
            "Actual expansion potential depends on local demand, "
            "merchant activity and acquisition economics."
        )

    else:

        st.info(
            "No markets have a positive merchant gap "
            "under the selected filters."
        )

    st.divider()
        # ========================================================
    # INTERACTIVE PARETO ANALYSIS
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'Market Concentration & Pareto Analysis</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Discover how market activity and expansion opportunities "
        "are concentrated across states and union territories."
    )

    # ========================================================
    # INTERACTIVE CONTROLS
    # ========================================================

    pareto_col1, pareto_col2 = st.columns([2, 1])

    pareto_metrics = {

        "Total Transactions":
            "Transaction_Count",

        "Registered Users":
            "Registered_Users",

        "Registered Merchants":
            "Registered_Merchants",

        "Estimated Merchant Gap":
            "Additional_Merchants"
    }

    with pareto_col1:

        pareto_selection = st.selectbox(

            "Select Analysis Metric",

            list(pareto_metrics.keys()),

            key="pareto_metric_selection"
        )

    with pareto_col2:

        pareto_threshold = st.slider(

            "Cumulative Contribution Target (%)",

            min_value=50,

            max_value=95,

            value=80,

            step=5,

            key="pareto_threshold_selection"
        )

    pareto_column = pareto_metrics[pareto_selection]

    # ========================================================
    # PREPARE PARETO DATA
    # ========================================================

    pareto_data = market_data[
        [
            "State",
            pareto_column,
            "Market_Segment"
        ]
    ].copy()

    pareto_data = pareto_data.sort_values(

        by=[pareto_column, "State"],

        ascending=[False, True]

    ).reset_index(drop=True)

    pareto_data["Rank"] = pareto_data.index + 1

    pareto_total = pareto_data[pareto_column].sum()

    if pareto_total > 0:

        # Individual contribution

        pareto_data["Contribution_Pct"] = (

            pareto_data[pareto_column] /
            pareto_total

        ) * 100

        # Cumulative contribution

        pareto_data["Cumulative_Pct"] = (

            pareto_data["Contribution_Pct"]
            .cumsum()
            .clip(upper=100)
        )

        # Identify minimum markets required
        # to reach the selected threshold

        threshold_index = int(

            np.searchsorted(

                pareto_data["Cumulative_Pct"].to_numpy(),

                pareto_threshold,

                side="left"
            )
        )

        number_of_markets = threshold_index + 1

        # Classify markets

        pareto_data["Contribution_Group"] = np.where(

            pareto_data["Rank"] <= number_of_markets,

            "Core Contributors",

            "Remaining Markets"
        )

        core_markets = pareto_data.head(
            number_of_markets
        ).copy()

        remaining_markets = pareto_data.iloc[
            number_of_markets:
        ].copy()

        core_contribution = core_markets[
            "Contribution_Pct"
        ].sum()

        remaining_contribution = remaining_markets[
            "Contribution_Pct"
        ].sum()

        market_percentage = (

            number_of_markets /
            len(pareto_data)

        ) * 100

        top_five_share = pareto_data.head(5)[
            "Contribution_Pct"
        ].sum()

        # ====================================================
        # PARETO KPI CARDS
        # ====================================================

        p1, p2, p3, p4 = st.columns(4)

        with p1:

            st.metric(

                "Core Markets",

                f"{number_of_markets} / {len(pareto_data)}",

                help=(
                    "Minimum number of markets required "
                    "to reach the selected contribution target."
                )
            )

        with p2:

            st.metric(

                "Core Market Contribution",

                f"{core_contribution:.2f}%"
            )

        with p3:

            st.metric(

                "Top 5 Market Share",

                f"{top_five_share:.2f}%"
            )

        with p4:

            st.metric(

                "Remaining Market Share",

                f"{remaining_contribution:.2f}%"
            )

        st.write("")

        # ====================================================
        # INTERACTIVE PARETO CHART
        # ====================================================

        from plotly.subplots import make_subplots

        fig_pareto = make_subplots(

            specs=[[{"secondary_y": True}]]
        )

        # Bar colours

        pareto_colors = [

            "#6739B7"
            if rank <= number_of_markets
            else "#D8CCF1"

            for rank in pareto_data["Rank"]
        ]

        # Individual contribution bars

        fig_pareto.add_trace(

            go.Bar(

                x=pareto_data["Rank"],

                y=pareto_data["Contribution_Pct"],

                name="Individual Contribution",

                marker=dict(
                    color=pareto_colors
                ),

                customdata=pareto_data[
                    [
                        "State",
                        pareto_column,
                        "Cumulative_Pct",
                        "Contribution_Group",
                        "Market_Segment"
                    ]
                ].to_numpy(),

                hovertemplate=(

                    "<b>%{customdata[0]}</b><br><br>"

                    "Rank: %{x}<br>"

                    + pareto_selection
                    + ": %{customdata[1]:,.0f}<br>"

                    "Individual Contribution: "
                    "%{y:.2f}%<br>"

                    "Cumulative Contribution: "
                    "%{customdata[2]:.2f}%<br>"

                    "Classification: "
                    "%{customdata[3]}<br>"

                    "Market Segment: "
                    "%{customdata[4]}"

                    "<extra></extra>"
                )
            ),

            secondary_y=False
        )

        # Cumulative contribution line

        fig_pareto.add_trace(

            go.Scatter(

                x=pareto_data["Rank"],

                y=pareto_data["Cumulative_Pct"],

                name="Cumulative Contribution",

                mode="lines+markers",

                line=dict(
                    color="#14B8A6",
                    width=3
                ),

                marker=dict(

                    size=7,

                    color="#14B8A6",

                    line=dict(
                        color="white",
                        width=1
                    )
                ),

                customdata=pareto_data["State"].to_numpy(),

                hovertemplate=(

                    "<b>%{customdata}</b><br>"

                    "Cumulative Contribution: "
                    "%{y:.2f}%"

                    "<extra></extra>"
                )
            ),

            secondary_y=True
        )

        # ====================================================
        # TARGET REFERENCE LINE
        # ====================================================

        fig_pareto.add_shape(

            type="line",

            xref="paper",

            x0=0,

            x1=1,

            yref="y2",

            y0=pareto_threshold,

            y1=pareto_threshold,

            line=dict(
                color="#EF4444",
                width=2,
                dash="dash"
            )
        )

        fig_pareto.add_annotation(

            xref="paper",

            x=0.99,

            yref="y2",

            y=pareto_threshold,

            text=f"{pareto_threshold}% Target",

            showarrow=False,

            yshift=13,

            bgcolor="white",

            font=dict(
                color="#EF4444",
                size=12
            )
        )

        # Vertical cutoff line

        fig_pareto.add_shape(

            type="line",

            xref="x",

            x0=number_of_markets + 0.5,

            x1=number_of_markets + 0.5,

            yref="paper",

            y0=0,

            y1=1,

            line=dict(
                color="#64748B",
                width=1.5,
                dash="dot"
            )
        )

        # Highlight threshold crossing point

        fig_pareto.add_trace(

            go.Scatter(

                x=[number_of_markets],

                y=[core_contribution],

                mode="markers",

                marker=dict(

                    size=14,

                    color="#EF4444",

                    line=dict(
                        width=2,
                        color="white"
                    )
                ),

                name="Target Reached",

                hovertemplate=(

                    f"<b>{number_of_markets} Markets</b><br>"

                    f"Contribution: {core_contribution:.2f}%"

                    "<extra></extra>"
                )
            ),

            secondary_y=True
        )

        # ====================================================
        # CHART DESIGN
        # ====================================================

        fig_pareto.update_layout(

            title=dict(

                text=(
                    f"Pareto Analysis — {pareto_selection}"
                    f" | Q{selected_quarter} {selected_year}"
                ),

                font=dict(
                    size=19,
                    color="#28243D"
                )
            ),

            template="plotly_white",

            height=620,

            bargap=0.22,

            paper_bgcolor="white",

            plot_bgcolor="white",

            hovermode="closest",

            margin=dict(
                l=30,
                r=50,
                t=110,
                b=150
            ),

            legend=dict(

                orientation="h",

                yanchor="bottom",

                y=1.02,

                xanchor="center",

                x=0.5,

                font=dict(size=12)
            ),

            font=dict(

                family="Arial",

                size=12,

                color="#475569"
            )
        )

        # X-Axis

        fig_pareto.update_xaxes(

            title="States and Union Territories",

            tickmode="array",

            tickvals=pareto_data["Rank"].tolist(),

            ticktext=pareto_data["State"].tolist(),

            tickangle=-65,

            tickfont=dict(size=10),

            showgrid=False,

            automargin=True
        )

        # Left Y-Axis

        fig_pareto.update_yaxes(

            title="Individual Contribution (%)",

            ticksuffix="%",

            showgrid=True,

            gridcolor="#EEF0F5",

            zeroline=False,

            rangemode="tozero",

            secondary_y=False
        )

        # Right Y-Axis

        fig_pareto.update_yaxes(

            title="Cumulative Contribution (%)",

            ticksuffix="%",

            range=[0, 105],

            dtick=10,

            showgrid=False,

            secondary_y=True
        )

        st.plotly_chart(

            fig_pareto,

            width="stretch",

            key="market_pareto_chart",

            config={
                "displaylogo": False
            }
        )

        st.caption(
            "🟣 Dark purple — Core contributors     |     "
            "Light purple — Remaining markets     |     "
            "🟢 Green line — Cumulative contribution     |     "
            "🔴 Red marker — Target reached"
        )

        # ====================================================
        # AUTOMATED PARETO INSIGHTS
        # ====================================================

        leading_state = pareto_data.iloc[0]["State"]

        leading_share = pareto_data.iloc[0][
            "Contribution_Pct"
        ]

        top_three_states = ", ".join(
            pareto_data.head(3)["State"].tolist()
        )

        st.markdown(
            f"""
            <div class="insight-box">

            <b>💡 Market Concentration Insight</b>

            <br><br>

            <b>{number_of_markets} out of
            {len(pareto_data)} markets</b>
            account for
            <b>{core_contribution:.2f}%</b>
            of national {pareto_selection.lower()}.

            These markets represent
            <b>{market_percentage:.2f}%</b>
            of all states and union territories.

            <br><br>

            <b>{leading_state}</b> is the largest
            contributor with a share of
            <b>{leading_share:.2f}%</b>.

            <br><br>

            <b>Top three contributing markets</b><br>

            {top_three_states}

            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        # ====================================================
        # METRIC SPECIFIC RECOMMENDATIONS
        # ====================================================

        if pareto_selection == "Total Transactions":

            pareto_recommendation = (
                "Prioritise transaction reliability and "
                "retention in core markets while investigating "
                "growth opportunities in less concentrated markets."
            )

        elif pareto_selection == "Registered Users":

            pareto_recommendation = (
                "Evaluate user activation and retention "
                "in high-registration markets. Investigate "
                "lower-registration markets using population "
                "and adoption data before prioritising acquisition."
            )

        elif pareto_selection == "Registered Merchants":

            pareto_recommendation = (
                "Assess merchant engagement and transaction "
                "productivity in markets with large merchant "
                "networks. Compare coverage against user demand."
            )

        else:

            pareto_recommendation = (
                f"Investigate these {number_of_markets} markets "
                f"first, as they represent "
                f"{core_contribution:.2f}% of the estimated "
                "national merchant gap. Validate district-level "
                "demand and acquisition costs before allocating "
                "expansion budgets."
            )

        st.success(
            f"🎯 Strategic Recommendation — "
            f"{pareto_recommendation}"
        )

        # ====================================================
        # DETAILED PARETO TABLE
        # ====================================================

        with st.expander(
            "View Detailed Pareto Analysis"
        ):

            pareto_table = pareto_data[
                [
                    "Rank",
                    "State",
                    pareto_column,
                    "Contribution_Pct",
                    "Cumulative_Pct",
                    "Contribution_Group",
                    "Market_Segment"
                ]
            ].copy()

            pareto_table = pareto_table.rename(

                columns={

                    pareto_column:
                        pareto_selection,

                    "Contribution_Pct":
                        "Contribution (%)",

                    "Cumulative_Pct":
                        "Cumulative Contribution (%)",

                    "Contribution_Group":
                        "Contribution Group",

                    "Market_Segment":
                        "Market Segment"
                }
            )

            st.dataframe(

                pareto_table.round(2),

                width="stretch",

                hide_index=True
            )

            st.download_button(

                label="Download Pareto Analysis CSV",

                data=pareto_table.to_csv(
                    index=False
                ).encode("utf-8"),

                file_name=(
                    f"Pareto_"
                    f"{pareto_selection.replace(' ', '_')}_"
                    f"Q{selected_quarter}_{selected_year}.csv"
                ),

                mime="text/csv",

                key="download_pareto_analysis"
            )

    else:

        st.info(
            "No positive values are available for "
            "the selected analysis metric."
        )

    st.divider()
        # ========================================================
    # MARKET INTELLIGENCE METHODOLOGY
    # ========================================================

    with st.expander(
        "📖 Understanding the Metrics & Methodology"
    ):

        st.markdown("""

        ### 1. Transaction Activity

        Measures quarterly transactions per registered user.

        ```
        Total Transactions / Registered Users
        ```

        ### 2. Merchant Density

        Measures the availability of registered merchants
        per 1,000 registered users.

        ```
        (Registered Merchants / Registered Users) × 1000
        ```

        ### 3. National Benchmark

        Calculated using national totals to account for
        differences in market size.

        ```
        Total National Merchants / Total National Users × 1000
        ```

        ### 4. Estimated Merchant Gap

        Estimates the additional registered merchants required
        to reach the current national merchant density.

        ```
        Target Merchants =
        ceil(Registered Users / National Users per Merchant)

        Merchant Gap =
        Maximum(0, Target Merchants - Existing Merchants)
        ```

        ### 5. Relative Coverage Shortfall

        Measures the percentage by which a market falls
        below national merchant density.

        ```
        Maximum(0, (National Density - State Density)
        / National Density × 100)
        ```

        ### 6. Market Segmentation

        Markets are classified using transaction activity
        and merchant density relative to national benchmarks.

        | Activity | Coverage | Strategy |
        |---|---|---|
        | High | Low | Expansion Priority |
        | High | High | Mature Market |
        | Low | Low | Market Development |
        | Low | High | User Activation |

        ### 7. Pareto Analysis

        Markets are ranked in descending order of their
        contribution to the selected metric.

        Cumulative contribution is calculated to identify
        the minimum number of markets required to reach
        the selected threshold.

        ### 8. Assumptions and Limitations

        - Registered users may include inactive accounts.
        - Registered merchants may include inactive merchants.
        - Transactions include different payment categories,
          including person-to-person payments.
        - Merchant density is a proxy for merchant coverage.
        - National benchmarks do not account for local population,
          geography, competition or purchasing power.
        - Estimated merchant gaps represent planning scenarios.
        - Recommendations require further commercial validation.

        """)

    st.caption(
        "Source — PhonePe Pulse | "
        "Independent market intelligence analysis | "
        "All estimates are derived from aggregate historical data."
    )

    st.divider()
   # ============================================================
# GROWTH ANALYTICS
# ============================================================

elif page == "Growth Analytics":

    st.markdown(
        '<div class="dashboard-title">Growth Analytics</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Monitor historical growth, identify emerging markets "
        "and evaluate the balance between user adoption "
        "and merchant expansion."
    )

    st.divider()

    # ========================================================
    # PREPARE HISTORICAL GROWTH DATA
    # ========================================================

    growth_transactions = transactions.copy()

    growth_users = users.copy()

    growth_merchants = merchants.copy()

    # Apply selected state filter

    if selected_state != "All India":

        growth_transactions = growth_transactions[
            growth_transactions["State"] == selected_state
        ]

        growth_users = growth_users[
            growth_users["State"] == selected_state
        ]

        growth_merchants = growth_merchants[
            growth_merchants["State"] == selected_state
        ]

    # ========================================================
    # QUARTERLY AGGREGATION
    # ========================================================

    growth_data = pd.concat(

        [

            growth_transactions.groupby(
                ["Year", "Quarter"]
            )["Transaction_Count"].sum(min_count=1),

            growth_users.groupby(
                ["Year", "Quarter"]
            )["Registered_Users"].sum(min_count=1),

            growth_merchants.groupby(
                ["Year", "Quarter"]
            )["Registered_Merchants"].sum(min_count=1)

        ],

        axis=1

    ).reset_index()

    growth_data = growth_data.sort_values(
        ["Year", "Quarter"]
    ).reset_index(drop=True)

    # ========================================================
    # CREATE QUARTER INDEX
    # ========================================================

    growth_data["Quarter_Index"] = (

        growth_data["Year"] * 4
        + growth_data["Quarter"] - 1

    )

    selected_index = (

        selected_year * 4
        + selected_quarter - 1

    )

    # Prevent future data from entering analysis

    growth_data = growth_data[
        growth_data["Quarter_Index"] <= selected_index
    ].copy()

    if growth_data.empty:

        st.warning(
            "No historical data available for this selection."
        )

        st.stop()

    # Ensure missing quarters do not distort growth rates

    growth_data = (

        growth_data
        .set_index("Quarter_Index")
        .reindex(
            range(
                int(growth_data["Quarter_Index"].min()),
                int(selected_index) + 1
            )
        )
        .rename_axis("Quarter_Index")
        .reset_index()
    )

    growth_data["Year"] = (
        growth_data["Quarter_Index"] // 4
    )

    growth_data["Quarter"] = (
        growth_data["Quarter_Index"] % 4 + 1
    )

    growth_data["Period"] = (

        growth_data["Year"].astype(str)

        + " Q"

        + growth_data["Quarter"].astype(str)

    )

    # ========================================================
    # ADDITIONAL BUSINESS METRICS
    # ========================================================

    growth_data["Transactions_Per_User"] = (

        growth_data["Transaction_Count"] /

        growth_data["Registered_Users"].replace(0, np.nan)

    )

    growth_data["Users_Per_Merchant"] = (

        growth_data["Registered_Users"] /

        growth_data["Registered_Merchants"].replace(0, np.nan)

    )

    growth_data["Merchant_Density"] = (

        growth_data["Registered_Merchants"] /

        growth_data["Registered_Users"].replace(0, np.nan)

    ) * 1000

    # ========================================================
    # CALCULATE QOQ AND YOY GROWTH
    # ========================================================

    growth_columns = {

        "Transaction_Count": "Transaction",

        "Registered_Users": "User",

        "Registered_Merchants": "Merchant",

        "Transactions_Per_User": "Activity",

        "Users_Per_Merchant": "Coverage",

        "Merchant_Density": "Density"
    }

    for column, name in growth_columns.items():

        previous_quarter_value = (
            growth_data[column]
            .shift(1)
            .replace(0, np.nan)
        )

        previous_year_value = (
            growth_data[column]
            .shift(4)
            .replace(0, np.nan)
        )

        # Quarter-on-quarter growth

        growth_data[f"{name}_QoQ"] = (

            (

                growth_data[column]
                / previous_quarter_value

            ) - 1

        ) * 100

        # Year-on-year growth

        growth_data[f"{name}_YoY"] = (

            (

                growth_data[column]
                / previous_year_value

            ) - 1

        ) * 100

    # ========================================================
    # USER VS MERCHANT GROWTH GAP
    # ========================================================

    growth_data["Growth_Gap_QoQ"] = (

        growth_data["User_QoQ"]
        - growth_data["Merchant_QoQ"]

    )

    growth_data["Growth_Gap_YoY"] = (

        growth_data["User_YoY"]
        - growth_data["Merchant_YoY"]

    )

    # ========================================================
    # GROWTH ACCELERATION
    # ========================================================

    for name in ["Transaction", "User", "Merchant"]:

        growth_data[f"{name}_Acceleration_QoQ"] = (

            growth_data[f"{name}_QoQ"].diff()

        )

        growth_data[f"{name}_Acceleration_YoY"] = (

            growth_data[f"{name}_YoY"].diff()

        )

    # ========================================================
    # INTERACTIVE GROWTH MODE
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'Growth Performance Overview</div>',
        unsafe_allow_html=True
    )

    growth_mode = st.radio(

        "Select Growth Comparison",

        [
            "Quarter-on-Quarter (QoQ)",
            "Year-on-Year (YoY)"
        ],

        horizontal=True,

        key="growth_analysis_mode"
    )

    if growth_mode == "Quarter-on-Quarter (QoQ)":

        growth_suffix = "QoQ"

        comparison_label = "previous quarter"

    else:

        growth_suffix = "YoY"

        comparison_label = "same quarter last year"

    st.caption(

        f"{selected_state} • "
        f"Q{selected_quarter} {selected_year} • "
        f"Compared with the {comparison_label}"

    )

    # ========================================================
    # EXTRACT CURRENT QUARTER VALUES
    # ========================================================

    current_growth = growth_data.iloc[-1]

    current_txn_growth = current_growth[
        f"Transaction_{growth_suffix}"
    ]

    current_user_growth = current_growth[
        f"User_{growth_suffix}"
    ]

    current_merchant_growth = current_growth[
        f"Merchant_{growth_suffix}"
    ]

    current_activity_growth = current_growth[
        f"Activity_{growth_suffix}"
    ]

    current_growth_gap = current_growth[
        f"Growth_Gap_{growth_suffix}"
    ]

    # ========================================================
    # FORMATTING FUNCTIONS
    # ========================================================

    def format_growth_value(value):

        if pd.isna(value) or not np.isfinite(value):

            return "N/A"

        return f"{value:+.2f}%"

    def format_acceleration(value):

        if pd.isna(value) or not np.isfinite(value):

            return None

        return f"{value:+.2f} pp"

    # ========================================================
    # GROWTH KPI CARDS
    # ========================================================

    growth_kpi1, growth_kpi2, growth_kpi3, growth_kpi4 = (
        st.columns(4)
    )

    with growth_kpi1:

        st.metric(

            "Transaction Growth",

            format_growth_value(current_txn_growth),

            delta=format_acceleration(
                current_growth[
                    f"Transaction_Acceleration_{growth_suffix}"
                ]
            ),

            help=(
                "Growth in transaction volume. "
                "The arrow shows the change in growth rate "
                "since the previous quarter, in percentage points."
            )
        )

    with growth_kpi2:

        st.metric(

            "User Growth",

            format_growth_value(current_user_growth),

            delta=format_acceleration(
                current_growth[
                    f"User_Acceleration_{growth_suffix}"
                ]
            ),

            help=(
                "Growth in registered users. "
                "The arrow represents acceleration "
                "or deceleration in the growth rate."
            )
        )

    with growth_kpi3:

        st.metric(

            "Merchant Growth",

            format_growth_value(current_merchant_growth),

            delta=format_acceleration(
                current_growth[
                    f"Merchant_Acceleration_{growth_suffix}"
                ]
            ),

            help=(
                "Growth in registered merchants. "
                "The arrow represents the change "
                "in merchant growth rate."
            )
        )

    with growth_kpi4:

        st.metric(

            "Transactions/User Growth",

            format_growth_value(current_activity_growth),

            help=(
                "Percentage change in quarterly "
                "transactions per registered user."
            )
        )

    st.write("")

    # ========================================================
    # DYNAMIC GROWTH INTELLIGENCE
    # ========================================================

    if pd.notna(current_growth_gap):

        if current_growth_gap > 0:

            growth_status = "Merchant Coverage Pressure"

            growth_message = (

                f"Registered user growth exceeded merchant "
                f"growth by <b>{current_growth_gap:.2f} "
                f"percentage points</b>. "

                "The number of registered users per merchant "
                "is increasing, suggesting that merchant "
                "coverage deserves further investigation."

            )

            growth_action = (

                "Evaluate district-level merchant gaps "
                "and identify markets where acquisition "
                "may need to accelerate."

            )

        elif current_growth_gap < 0:

            growth_status = "Improving Merchant Coverage"

            growth_message = (

                f"Merchant growth exceeded registered user "
                f"growth by <b>{abs(current_growth_gap):.2f} "
                f"percentage points</b>. "

                "Registered merchant density is improving."

            )

            growth_action = (

                "Monitor merchant activation, transaction "
                "activity and network utilisation."

            )

        else:

            growth_status = "Balanced Growth"

            growth_message = (

                "Registered users and merchants are growing "
                "at the same rate."

            )

            growth_action = (

                "Continue monitoring transaction activity "
                "and merchant engagement."

            )

        st.markdown(

            f"""
            <div class="insight-box">

            <b>📊 Growth Intelligence — {growth_status}</b>

            <br><br>

            {growth_message}

            <br><br>

            <b>Recommended Action</b><br>

            {growth_action}

            </div>
            """,

            unsafe_allow_html=True
        )

    else:

        st.info(

            "Insufficient historical data for the "
            "selected growth comparison. "
            "Please select a later quarter."

        )

    st.caption(
        "pp = percentage points. KPI arrows indicate "
        "the change in growth rate since the previous quarter."
    )

    st.divider()
        # ========================================================
    # INTERACTIVE HISTORICAL GROWTH TRENDS
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'Historical Growth Trends</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Compare historical growth rates across transactions, "
        "registered users, merchants and user engagement."
    )

    # ========================================================
    # INTERACTIVE CHART CONTROLS
    # ========================================================

    trend_col1, trend_col2 = st.columns([1, 2])

    with trend_col1:

        growth_time_range = st.selectbox(

            "Select Time Range",

            [
                "Last 4 Quarters",
                "Last 8 Quarters",
                "Last 12 Quarters",
                "Last 20 Quarters",
                "All Quarters"
            ],

            index=2,

            key="growth_historical_time_range"
        )

    # Available growth metrics

    trend_metrics = {

        "Transaction Growth":
            f"Transaction_{growth_suffix}",

        "User Growth":
            f"User_{growth_suffix}",

        "Merchant Growth":
            f"Merchant_{growth_suffix}",

        "Transactions per User Growth":
            f"Activity_{growth_suffix}",

        "Merchant Density Growth":
            f"Density_{growth_suffix}"
    }

    with trend_col2:

        selected_growth_metrics = st.multiselect(

            "Select Growth Metrics",

            options=list(trend_metrics.keys()),

            default=[
                "Transaction Growth",
                "User Growth",
                "Merchant Growth"
            ],

            key="growth_historical_metrics"
        )

    # ========================================================
    # APPLY TIME RANGE FILTER
    # ========================================================

    growth_range_options = {

        "Last 4 Quarters": 4,

        "Last 8 Quarters": 8,

        "Last 12 Quarters": 12,

        "Last 20 Quarters": 20,

        "All Quarters": len(growth_data)
    }

    growth_chart_data = growth_data.tail(

        growth_range_options[growth_time_range]

    ).copy()

    # Chart colours

    growth_colors = {

        "Transaction Growth": "#6739B7",

        "User Growth": "#14B8A6",

        "Merchant Growth": "#F59E0B",

        "Transactions per User Growth": "#3B82F6",

        "Merchant Density Growth": "#EC4899"
    }

    # ========================================================
    # CREATE INTERACTIVE LINE CHART
    # ========================================================

    if selected_growth_metrics:

        available_metrics = [

            metric

            for metric in selected_growth_metrics

            if growth_chart_data[
                trend_metrics[metric]
            ].notna().any()
        ]

        if available_metrics:

            fig_growth = go.Figure()

            for metric in available_metrics:

                metric_column = trend_metrics[metric]

                fig_growth.add_trace(

                    go.Scatter(

                        x=growth_chart_data["Period"],

                        y=growth_chart_data[metric_column],

                        mode="lines+markers",

                        name=metric,

                        connectgaps=False,

                        line=dict(

                            color=growth_colors[metric],

                            width=3
                        ),

                        marker=dict(

                            size=8,

                            color=growth_colors[metric],

                            line=dict(

                                color="white",

                                width=1.5
                            )
                        ),

                        hovertemplate=(

                            "<b>%{x}</b><br>"

                            + metric

                            + ": %{y:.2f}%"

                            + "<extra></extra>"
                        )
                    )
                )

            # =================================================
            # ZERO GROWTH REFERENCE LINE
            # =================================================

            fig_growth.add_hline(

                y=0,

                line_width=1.5,

                line_dash="dash",

                line_color="#94A3B8"
            )

            # =================================================
            # CHART LAYOUT
            # =================================================

            fig_growth.update_layout(

                title=dict(

                    text=(
                        f"{growth_suffix} Growth Trends"
                        f" | {selected_state}"
                    ),

                    font=dict(

                        size=20,

                        color="#28243D"
                    )
                ),

                template="plotly_white",

                height=530,

                hovermode="x unified",

                paper_bgcolor="white",

                plot_bgcolor="white",

                margin=dict(

                    l=30,

                    r=40,

                    t=125,

                    b=80
                ),

                legend=dict(

                    orientation="h",

                    yanchor="bottom",

                    y=1.02,

                    xanchor="center",

                    x=0.5,

                    title_text="",

                    font=dict(size=12)
                ),

                font=dict(

                    family="Arial",

                    size=13,

                    color="#475569"
                )
            )

            # =================================================
            # X-AXIS FORMATTING
            # =================================================

            quarter_labels = growth_chart_data[
                "Period"
            ].tolist()

            tick_interval = max(

                1,

                int(np.ceil(len(quarter_labels) / 12))
            )

            visible_ticks = quarter_labels[::tick_interval]

            if quarter_labels[-1] not in visible_ticks:

                visible_ticks.append(quarter_labels[-1])

            fig_growth.update_xaxes(

                title="Year and Quarter",

                tickmode="array",

                tickvals=visible_ticks,

                tickangle=-35,

                tickfont=dict(size=12),

                showgrid=False,

                automargin=True,

                categoryorder="array",

                categoryarray=quarter_labels
            )

            # =================================================
            # Y-AXIS FORMATTING
            # =================================================

            fig_growth.update_yaxes(

                title="Growth Rate (%)",

                ticksuffix="%",

                showgrid=True,

                gridcolor="#EEF0F5",

                zeroline=False,

                automargin=True,

                tickfont=dict(size=12)
            )

            # Display chart

            st.plotly_chart(

                fig_growth,

                width="stretch",

                key="historical_growth_trend_chart",

                config={

                    "displaylogo": False,

                    "scrollZoom": False
                }
            )

            st.caption(

                "Click a legend item to hide a metric. "
                "Drag over the chart to zoom into a period. "
                "Double-click to reset the view."

            )

            # =================================================
            # EARLY GROWTH VOLATILITY WARNING
            # =================================================

            selected_columns = [

                trend_metrics[metric]

                for metric in available_metrics
            ]

            max_growth = growth_chart_data[
                selected_columns
            ].abs().max().max()

            if max_growth > 100:

                st.info(

                    "High growth rates detected in the selected "
                    "period. Early-stage growth can be amplified "
                    "by a small starting base. Select a shorter "
                    "time range to examine recent trends."

                )

            # =================================================
            # AUTOMATED HISTORICAL GROWTH INSIGHTS
            # =================================================

            st.markdown("#### Growth Performance Insights")

            insight_metric = st.selectbox(

                "Select Metric for Detailed Analysis",

                available_metrics,

                key="detailed_growth_insight_metric"
            )

            insight_column = trend_metrics[insight_metric]

            insight_data = growth_chart_data[

                ["Period", insight_column]

            ].dropna().copy()

            if not insight_data.empty:

                average_growth = insight_data[
                    insight_column
                ].mean()

                highest_growth = insight_data[
                    insight_column
                ].max()

                lowest_growth = insight_data[
                    insight_column
                ].min()

                positive_quarters = (

                    insight_data[insight_column] > 0

                ).sum()

                negative_quarters = (

                    insight_data[insight_column] < 0

                ).sum()

                highest_period = insight_data.loc[

                    insight_data[insight_column].idxmax(),

                    "Period"
                ]

                lowest_period = insight_data.loc[

                    insight_data[insight_column].idxmin(),

                    "Period"
                ]

                growth_consistency = (

                    positive_quarters / len(insight_data)

                ) * 100

                # =============================================
                # HISTORICAL PERFORMANCE CARDS
                # =============================================

                h1, h2, h3, h4 = st.columns(4)

                with h1:

                    st.metric(

                        "Average Growth",

                        f"{average_growth:+.2f}%",

                        help=(
                            "Arithmetic mean of the available "
                            "growth rates in the selected period."
                        )
                    )

                with h2:

                    st.metric(

                        "Highest Growth",

                        f"{highest_growth:+.2f}%"
                    )

                    st.caption(highest_period)

                with h3:

                    st.metric(

                        "Lowest Growth",

                        f"{lowest_growth:+.2f}%"
                    )

                    st.caption(lowest_period)

                with h4:

                    st.metric(

                        "Growth Consistency",

                        f"{growth_consistency:.1f}%",

                        help=(
                            "Percentage of available quarters "
                            "with positive growth."
                        )
                    )

                st.write("")

                # =============================================
                # DYNAMIC TREND INTERPRETATION
                # =============================================

                if len(insight_data) >= 2:

                    latest_growth_rate = insight_data[
                        insight_column
                    ].iloc[-1]

                    first_growth_rate = insight_data[
                        insight_column
                    ].iloc[0]

                    growth_rate_change = (

                        latest_growth_rate -
                        first_growth_rate
                    )

                    if growth_rate_change > 0:

                        trend_message = (

                            f"The growth rate increased by "
                            f"<b>{abs(growth_rate_change):.2f} "
                            f"percentage points</b> between "
                            f"the first and last available "
                            f"quarters in the selected range."
                        )

                    elif growth_rate_change < 0:

                        trend_message = (

                            f"The growth rate decreased by "
                            f"<b>{abs(growth_rate_change):.2f} "
                            f"percentage points</b> between "
                            f"the first and last available "
                            f"quarters in the selected range."
                        )

                    else:

                        trend_message = (

                            "The first and last available "
                            "growth rates were equal."
                        )

                else:

                    trend_message = (

                        "More historical data is required "
                        "to assess changes in growth rates."
                    )

                st.markdown(

                    f"""
                    <div class="insight-box">

                    <b>📈 Historical Growth Intelligence</b>

                    <br><br>

                    <b>{insight_metric}</b> in
                    <b>{selected_state}</b>
                    averaged
                    <b>{average_growth:+.2f}%</b>
                    during the selected period.

                    <br><br>

                    The highest growth rate was recorded in
                    <b>{highest_period}</b>
                    at <b>{highest_growth:+.2f}%</b>,
                    while the lowest was recorded in
                    <b>{lowest_period}</b>
                    at <b>{lowest_growth:+.2f}%</b>.

                    <br><br>

                    Positive growth was observed in
                    <b>{positive_quarters} out of
                    {len(insight_data)} quarters</b>.

                    <br><br>

                    {trend_message}

                    </div>
                    """,

                    unsafe_allow_html=True
                )

            # =================================================
            # DOWNLOAD HISTORICAL GROWTH REPORT
            # =================================================

            with st.expander(
                "View Historical Growth Data"
            ):

                growth_export = growth_chart_data[
                    ["Period"] + selected_columns
                ].copy()

                growth_export = growth_export.rename(

                    columns={

                        trend_metrics[metric]:
                            f"{metric} (%)"

                        for metric in available_metrics
                    }
                )

                growth_export = growth_export.sort_index(
                    ascending=False
                )

                st.dataframe(

                    growth_export.round(2),

                    width="stretch",

                    hide_index=True
                )

                st.download_button(

                    label="Download Growth Report",

                    data=growth_export.to_csv(
                        index=False
                    ).encode("utf-8"),

                    file_name=(

                        f"Growth_Report_"
                        f"{selected_state}_"
                        f"{growth_suffix}_"
                        f"Q{selected_quarter}_"
                        f"{selected_year}.csv"
                    ),

                    mime="text/csv",

                    key="download_historical_growth"
                )

        else:

            st.info(

                "Insufficient historical data for the "
                "selected growth metrics. Please select "
                "a later quarter."

            )

    else:

        st.warning(

            "Please select at least one growth metric."
        )

    st.divider()
        # ========================================================
    # USER VS MERCHANT GROWTH GAP ANALYSIS
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'User vs Merchant Growth Gap</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Evaluate whether merchant acquisition is keeping "
        "pace with registered user growth."
    )

    # ========================================================
    # PREPARE GROWTH GAP DATA
    # ========================================================

    gap_user_column = f"User_{growth_suffix}"

    gap_merchant_column = f"Merchant_{growth_suffix}"

    gap_column = f"Growth_Gap_{growth_suffix}"

    gap_history = growth_chart_data[
        [
            "Period",
            "Quarter_Index",
            gap_user_column,
            gap_merchant_column,
            gap_column
        ]
    ].copy()

    valid_gap_history = gap_history.dropna(
        subset=[gap_column]
    ).copy()

    # ========================================================
    # GROWTH GAP KPI CARDS
    # ========================================================

    if not valid_gap_history.empty:

        average_gap = valid_gap_history[
            gap_column
        ].mean()

        positive_gap_quarters = (

            valid_gap_history[gap_column] > 0

        ).sum()

        negative_gap_quarters = (

            valid_gap_history[gap_column] < 0

        ).sum()

        pressure_frequency = (

            positive_gap_quarters /
            len(valid_gap_history)

        ) * 100

        gap_k1, gap_k2, gap_k3, gap_k4 = st.columns(4)

        with gap_k1:

            st.metric(

                "Current Growth Gap",

                (
                    f"{current_growth_gap:+.2f} pp"
                    if pd.notna(current_growth_gap)
                    else "N/A"
                ),

                help=(
                    "Registered user growth minus "
                    "registered merchant growth."
                )
            )

        with gap_k2:

            st.metric(

                "Average Growth Gap",

                f"{average_gap:+.2f} pp"
            )

        with gap_k3:

            st.metric(

                "Coverage Pressure Quarters",

                f"{positive_gap_quarters} / "
                f"{len(valid_gap_history)}"
            )

        with gap_k4:

            st.metric(

                "Pressure Frequency",

                f"{pressure_frequency:.2f}%",

                help=(
                    "Percentage of quarters where user "
                    "growth exceeded merchant growth."
                )
            )

        st.write("")

        st.caption(

            f"{selected_state} • {growth_suffix} comparison • "
            f"{growth_time_range} • "
            "Growth gap measured in percentage points (pp)."

        )

        # ====================================================
        # USER VS MERCHANT GROWTH LINE CHART
        # ====================================================

        fig_user_merchant = go.Figure()

        # User growth

        fig_user_merchant.add_trace(

            go.Scatter(

                x=gap_history["Period"],

                y=gap_history[gap_user_column],

                name="User Growth",

                mode="lines+markers",

                connectgaps=False,

                line=dict(
                    color="#6739B7",
                    width=3
                ),

                marker=dict(

                    size=8,

                    color="#6739B7",

                    line=dict(
                        color="white",
                        width=1.5
                    )
                ),

                hovertemplate=(

                    "<b>%{x}</b><br>"

                    "User Growth: %{y:.2f}%"

                    "<extra></extra>"
                )
            )
        )

        # Merchant growth

        fig_user_merchant.add_trace(

            go.Scatter(

                x=gap_history["Period"],

                y=gap_history[gap_merchant_column],

                name="Merchant Growth",

                mode="lines+markers",

                connectgaps=False,

                line=dict(
                    color="#14B8A6",
                    width=3
                ),

                marker=dict(

                    size=8,

                    color="#14B8A6",

                    line=dict(
                        color="white",
                        width=1.5
                    )
                ),

                hovertemplate=(

                    "<b>%{x}</b><br>"

                    "Merchant Growth: %{y:.2f}%"

                    "<extra></extra>"
                )
            )
        )

        fig_user_merchant.add_hline(

            y=0,

            line_dash="dash",

            line_color="#94A3B8",

            line_width=1.5
        )

        fig_user_merchant.update_layout(

            title=dict(

                text=(
                    f"User vs Merchant Growth"
                    f" | {growth_suffix}"
                ),

                font=dict(
                    size=19,
                    color="#28243D"
                )
            ),

            template="plotly_white",

            height=460,

            hovermode="x unified",

            paper_bgcolor="white",

            plot_bgcolor="white",

            margin=dict(
                l=30,
                r=40,
                t=100,
                b=70
            ),

            legend=dict(

                orientation="h",

                yanchor="bottom",

                y=1.02,

                xanchor="center",

                x=0.5
            ),

            font=dict(
                family="Arial",
                size=13,
                color="#475569"
            )
        )

        gap_periods = gap_history["Period"].tolist()

        gap_tick_interval = max(
            1,
            int(np.ceil(len(gap_periods) / 12))
        )

        gap_ticks = gap_periods[::gap_tick_interval]

        if gap_periods[-1] not in gap_ticks:

            gap_ticks.append(gap_periods[-1])

        fig_user_merchant.update_xaxes(

            title="Year and Quarter",

            tickmode="array",

            tickvals=gap_ticks,

            tickangle=-35,

            showgrid=False,

            automargin=True
        )

        fig_user_merchant.update_yaxes(

            title="Growth Rate (%)",

            ticksuffix="%",

            gridcolor="#EEF0F5",

            zeroline=False
        )

        st.plotly_chart(

            fig_user_merchant,

            width="stretch",

            key="user_merchant_growth_comparison",

            config={
                "displaylogo": False
            }
        )

        # ====================================================
        # HISTORICAL GROWTH GAP BAR CHART
        # ====================================================

        gap_bar_colors = [

            "#EF4444" if value > 0

            else "#10B981" if value < 0

            else "#94A3B8"

            for value in gap_history[gap_column]
        ]

        fig_growth_gap = go.Figure()

        fig_growth_gap.add_trace(

            go.Bar(

                x=gap_history["Period"],

                y=gap_history[gap_column],

                marker=dict(
                    color=gap_bar_colors
                ),

                text=[

                    f"{value:+.2f}"

                    if pd.notna(value)
                    and len(gap_history) <= 12

                    else ""

                    for value in gap_history[gap_column]
                ],

                textposition="outside",

                cliponaxis=False,

                customdata=gap_history[
                    [
                        gap_user_column,
                        gap_merchant_column
                    ]
                ].to_numpy(),

                hovertemplate=(

                    "<b>%{x}</b><br><br>"

                    "User Growth: "
                    "%{customdata[0]:.2f}%<br>"

                    "Merchant Growth: "
                    "%{customdata[1]:.2f}%<br>"

                    "Growth Gap: %{y:+.2f} pp"

                    "<extra></extra>"
                )
            )
        )

        fig_growth_gap.add_hline(

            y=0,

            line_width=1.8,

            line_color="#475569"
        )

        fig_growth_gap.update_layout(

            title=dict(

                text="Merchant Coverage Pressure Over Time",

                font=dict(
                    size=19,
                    color="#28243D"
                )
            ),

            template="plotly_white",

            height=420,

            showlegend=False,

            bargap=0.30,

            paper_bgcolor="white",

            plot_bgcolor="white",

            margin=dict(
                l=30,
                r=40,
                t=75,
                b=70
            ),

            font=dict(
                family="Arial",
                size=13,
                color="#475569"
            )
        )

        fig_growth_gap.update_xaxes(

            title="Year and Quarter",

            tickmode="array",

            tickvals=gap_ticks,

            tickangle=-35,

            showgrid=False,

            automargin=True
        )

        fig_growth_gap.update_yaxes(

            title="Growth Gap (pp)",

            ticksuffix=" pp",

            gridcolor="#EEF0F5",

            zeroline=False
        )

        st.plotly_chart(

            fig_growth_gap,

            width="stretch",

            key="historical_growth_gap_chart",

            config={
                "displaylogo": False
            }
        )

        st.caption(

            "🔴 User growth exceeds merchant growth     |     "
            "🟢 Merchant growth exceeds user growth"

        )

        # ====================================================
        # HISTORICAL COVERAGE INSIGHT
        # ====================================================

        st.markdown(

            f"""
            <div class="insight-box">

            <b>💡 Merchant Coverage Insight</b>

            <br><br>

            During the selected period,
            <b>{selected_state}</b> experienced higher
            registered user growth than merchant growth in
            <b>{positive_gap_quarters} out of
            {len(valid_gap_history)} quarters</b>.

            <br><br>

            The average growth gap was
            <b>{average_gap:+.2f} percentage points</b>.

            Merchant growth exceeded registered user growth
            in <b>{negative_gap_quarters} quarters</b>.

            <br><br>

            Coverage pressure was observed in
            <b>{pressure_frequency:.2f}%</b>
            of the available growth observations.

            </div>
            """,

            unsafe_allow_html=True
        )

    else:

        st.info(
            "Insufficient historical data to calculate "
            "the user and merchant growth gap."
        )

    st.divider()
        # ========================================================
    # STATE-WISE MERCHANT COVERAGE PRESSURE
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'State-wise Coverage Pressure</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Compare user and merchant growth across all "
        "36 states and union territories."
    )

    # ========================================================
    # INTERACTIVE CONTROLS
    # ========================================================

    pressure_col1, pressure_col2 = st.columns(2)

    with pressure_col1:

        persistence_window = st.selectbox(

            "Consecutive Quarters for Persistent Pressure",

            [2, 3, 4, 6, 8],

            index=1,

            key="coverage_persistence_window"
        )

    with pressure_col2:

        pressure_rank_limit = st.selectbox(

            "Display Markets",

            [5, 10, 15, 20, "All"],

            index=1,

            key="coverage_pressure_rank_limit"
        )

    # ========================================================
    # PREPARE STATE-LEVEL HISTORICAL DATA
    # ========================================================

    pressure_users = (

        users.groupby(

            ["State", "Year", "Quarter"],

            as_index=False

        )["Registered_Users"].sum(min_count=1)
    )

    pressure_merchants = (

        merchants.groupby(

            ["State", "Year", "Quarter"],

            as_index=False

        )["Registered_Merchants"].sum(min_count=1)
    )

    pressure_data = pressure_users.merge(

        pressure_merchants,

        on=["State", "Year", "Quarter"],

        how="outer",

        validate="one_to_one"
    )

    pressure_data["Quarter_Index"] = (

        pressure_data["Year"] * 4
        + pressure_data["Quarter"] - 1

    )

    # Exclude future quarters

    pressure_data = pressure_data[

        pressure_data["Quarter_Index"] <= selected_index

    ].copy()

    # Set growth comparison period

    growth_lag = 1 if growth_suffix == "QoQ" else 4

    # Construct complete quarterly calendar

    pressure_calendar = list(

        range(

            int(selected_index) - persistence_window
            - growth_lag + 1,

            int(selected_index) + 1
        )
    )

    pressure_states = sorted(
        pressure_data["State"].unique()
    )

    pressure_index = pd.MultiIndex.from_product(

        [pressure_states, pressure_calendar],

        names=["State", "Quarter_Index"]
    )

    pressure_data = (

        pressure_data

        .set_index(["State", "Quarter_Index"])

        .reindex(pressure_index)

        .reset_index()
    )

    # ========================================================
    # CALCULATE STATE-WISE GROWTH
    # ========================================================

    previous_state_users = (

        pressure_data.groupby("State")[
            "Registered_Users"
        ]

        .shift(growth_lag)

        .replace(0, np.nan)
    )

    previous_state_merchants = (

        pressure_data.groupby("State")[
            "Registered_Merchants"
        ]

        .shift(growth_lag)

        .replace(0, np.nan)
    )

    pressure_data["User_Growth"] = (

        (

            pressure_data["Registered_Users"]
            / previous_state_users

        ) - 1

    ) * 100

    pressure_data["Merchant_Growth"] = (

        (

            pressure_data["Registered_Merchants"]
            / previous_state_merchants

        ) - 1

    ) * 100

    pressure_data["Growth_Gap"] = (

        pressure_data["User_Growth"]
        - pressure_data["Merchant_Growth"]

    )

    # ========================================================
    # DETECT PERSISTENT COVERAGE PRESSURE
    # ========================================================

    recent_pressure = pressure_data[

        pressure_data["Quarter_Index"]
        > selected_index - persistence_window

    ].copy()

    pressure_summary = (

        recent_pressure.groupby("State")

        .agg(

            Valid_Quarters=("Growth_Gap", "count"),

            Pressure_Quarters=(
                "Growth_Gap",
                lambda x: (x > 0).sum()
            ),

            Average_Gap=("Growth_Gap", "mean")

        )

        .reset_index()
    )

    current_pressure = pressure_data[

        pressure_data["Quarter_Index"] == selected_index

    ].copy()

    current_pressure = current_pressure.merge(

        pressure_summary,

        on="State",

        how="left",

        validate="one_to_one"
    )

    # ========================================================
    # MARKET PRESSURE CLASSIFICATION
    # ========================================================

    current_pressure["Pressure_Status"] = np.select(

        [

            current_pressure["Growth_Gap"].isna(),

            (
                current_pressure["Pressure_Quarters"]
                == persistence_window
            ),

            current_pressure["Growth_Gap"] > 0,

            current_pressure["Growth_Gap"] < 0

        ],

        [

            "Insufficient Data",

            "Persistent Pressure",

            "Current Pressure",

            "Improving Coverage"

        ],

        default="Balanced Growth"
    )

    # ========================================================
    # SUMMARY KPI CARDS
    # ========================================================

    pressure_count = (

        current_pressure["Growth_Gap"] > 0

    ).sum()

    persistent_count = (

        current_pressure["Pressure_Status"]
        == "Persistent Pressure"

    ).sum()

    improving_count = (

        current_pressure["Growth_Gap"] < 0

    ).sum()

    valid_market_count = current_pressure[
        "Growth_Gap"
    ].notna().sum()

    pr1, pr2, pr3, pr4 = st.columns(4)

    with pr1:

        st.metric(

            "Markets Analysed",

            int(valid_market_count)
        )

    with pr2:

        st.metric(

            "Markets Under Pressure",

            int(pressure_count)
        )

    with pr3:

        st.metric(

            "Persistent Pressure",

            int(persistent_count),

            help=(
                "Markets where user growth exceeded "
                "merchant growth in every quarter "
                "of the selected persistence window."
            )
        )

    with pr4:

        st.metric(

            "Improving Coverage",

            int(improving_count)
        )

    st.write("")

    # ========================================================
    # STATE-WISE GROWTH GAP RANKING
    # ========================================================

    pressure_ranking = (

        current_pressure

        .dropna(subset=["Growth_Gap"])

        .sort_values(

            by=["Growth_Gap", "State"],

            ascending=[False, True]

        )

        .reset_index(drop=True)
    )

    pressure_ranking["Rank"] = (
        pressure_ranking.index + 1
    )

    if pressure_rank_limit == "All":

        pressure_chart = pressure_ranking.copy()

    else:

        pressure_chart = pressure_ranking.head(
            int(pressure_rank_limit)
        ).copy()

    pressure_chart = pressure_chart.sort_values(
        "Growth_Gap"
    )

    pressure_colors = {

        "Persistent Pressure": "#DC2626",

        "Current Pressure": "#F59E0B",

        "Improving Coverage": "#10B981",

        "Balanced Growth": "#94A3B8"
    }

    if not pressure_chart.empty:

        fig_pressure = go.Figure()

        fig_pressure.add_trace(

            go.Bar(

                x=pressure_chart["Growth_Gap"],

                y=pressure_chart["State"],

                orientation="h",

                marker=dict(

                    color=pressure_chart[
                        "Pressure_Status"
                    ].map(pressure_colors)
                ),

                text=[

                    f"{value:+.2f} pp"

                    for value in pressure_chart[
                        "Growth_Gap"
                    ]
                ],

                textposition="outside",

                cliponaxis=False,

                customdata=pressure_chart[
                    [
                        "User_Growth",
                        "Merchant_Growth",
                        "Pressure_Status",
                        "Pressure_Quarters",
                        "Valid_Quarters",
                        "Average_Gap"
                    ]
                ].to_numpy(),

                hovertemplate=(

                    "<b>%{y}</b><br><br>"

                    "User Growth: "
                    "%{customdata[0]:.2f}%<br>"

                    "Merchant Growth: "
                    "%{customdata[1]:.2f}%<br>"

                    "Growth Gap: %{x:+.2f} pp<br>"

                    "Status: %{customdata[2]}<br>"

                    "Pressure Quarters: "
                    "%{customdata[3]} / "
                    "%{customdata[4]}<br>"

                    "Average Gap: "
                    "%{customdata[5]:.2f} pp"

                    "<extra></extra>"
                )
            )
        )

        fig_pressure.add_vline(

            x=0,

            line_color="#64748B",

            line_width=1.5
        )

        fig_pressure.update_layout(

            title=dict(

                text=(
                    f"State-wise Growth Gap Ranking"
                    f" | {growth_suffix}"
                ),

                font=dict(
                    size=19,
                    color="#28243D"
                )
            ),

            template="plotly_white",

            height=max(
                450,
                len(pressure_chart) * 40 + 120
            ),

            showlegend=False,

            bargap=0.30,

            paper_bgcolor="white",

            plot_bgcolor="white",

            margin=dict(
                l=40,
                r=100,
                t=75,
                b=50
            )
        )

        gap_extent = max(
            pressure_chart["Growth_Gap"].abs().max(),
            0.1
        )

        fig_pressure.update_xaxes(

            title="User Growth − Merchant Growth (pp)",

            ticksuffix=" pp",

            gridcolor="#EEF0F5",

            zeroline=False,

            range=[

                min(0, pressure_chart["Growth_Gap"].min())
                - gap_extent * 0.20,

                max(0, pressure_chart["Growth_Gap"].max())
                + gap_extent * 0.25
            ]
        )

        fig_pressure.update_yaxes(

            title="",

            automargin=True,

            showgrid=False,

            tickfont=dict(size=12)
        )

        st.plotly_chart(

            fig_pressure,

            width="stretch",

            key="state_coverage_pressure_chart",

            config={
                "displaylogo": False
            }
        )

        st.caption(

            "🔴 Persistent Pressure     |     "
            "🟠 Current Pressure     |     "
            "🟢 Improving Coverage     |     "
            "⚪ Balanced Growth"
        )

        # ====================================================
        # AUTOMATED EXPANSION RECOMMENDATIONS
        # ====================================================

        persistent_markets = pressure_ranking[

            pressure_ranking["Pressure_Status"]
            == "Persistent Pressure"

        ].copy()

        if not persistent_markets.empty:

            top_pressure_states = ", ".join(

                persistent_markets["State"]
                .head(5)
                .tolist()
            )

            st.markdown(

                f"""
                <div class="insight-box">

                <b>🎯 Persistent Merchant Coverage Pressure</b>

                <br><br>

                <b>{persistent_count} markets</b>
                experienced faster registered user growth
                than merchant growth for
                <b>{persistence_window} consecutive quarters</b>.

                <br><br>

                <b>Markets requiring further investigation</b>
                <br>

                {top_pressure_states}

                <br><br>

                <b>Recommended Action</b><br>

                Evaluate district-level merchant density,
                transaction activity and acquisition costs
                in these markets before prioritising
                expansion investments.

                </div>
                """,

                unsafe_allow_html=True
            )

        elif (
            current_pressure["Valid_Quarters"]
            < persistence_window
        ).all():

            st.info(
                "Insufficient history to assess persistent "
                "coverage pressure over the selected window."
            )

        else:

            st.success(

                "No markets with sufficient historical data "
                "experienced continuous coverage pressure "
                "throughout the selected window."
            )

        # ====================================================
        # DETAILED PRESSURE REPORT
        # ====================================================

        with st.expander(
            "View Detailed Coverage Pressure Report"
        ):

            pressure_export = pressure_ranking[
                [
                    "Rank",
                    "State",
                    "User_Growth",
                    "Merchant_Growth",
                    "Growth_Gap",
                    "Pressure_Quarters",
                    "Valid_Quarters",
                    "Average_Gap",
                    "Pressure_Status"
                ]
            ].copy()

            pressure_export = pressure_export.rename(

                columns={

                    "User_Growth":
                        "User Growth (%)",

                    "Merchant_Growth":
                        "Merchant Growth (%)",

                    "Growth_Gap":
                        "Growth Gap (pp)",

                    "Pressure_Quarters":
                        "Pressure Quarters",

                    "Valid_Quarters":
                        "Valid Quarters",

                    "Average_Gap":
                        "Average Gap (pp)",

                    "Pressure_Status":
                        "Coverage Status"
                }
            )

            st.dataframe(

                pressure_export.round(2),

                width="stretch",

                hide_index=True
            )

            st.download_button(

                label="Download Coverage Pressure Report",

                data=pressure_export.to_csv(
                    index=False
                ).encode("utf-8"),

                file_name=(

                    f"Coverage_Pressure_"
                    f"{growth_suffix}_"
                    f"Q{selected_quarter}_"
                    f"{selected_year}.csv"
                ),

                mime="text/csv",

                key="download_coverage_pressure"
            )

    else:

        st.info(

            "Insufficient historical data for "
            "state-level coverage analysis."
        )

    st.caption(

        "Persistent pressure is a screening indicator. "
        "It does not establish an actual merchant shortage. "
        "Registered accounts may include inactive users "
        "and merchants."

    )

    st.divider()
        # ========================================================
    # GROWTH ACCELERATION AND DECELERATION
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'Growth Acceleration & Deceleration</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Identify changes in growth momentum and detect "
        "early signs of market slowdown."
    )

    # ========================================================
    # INTERACTIVE CONTROLS
    # ========================================================

    acceleration_options = {

        "Transaction Growth": "Transaction",

        "User Growth": "User",

        "Merchant Growth": "Merchant"
    }

    acceleration_metric = st.selectbox(

        "Select Acceleration Metric",

        list(acceleration_options.keys()),

        key="acceleration_metric_selector"
    )

    acceleration_name = acceleration_options[
        acceleration_metric
    ]

    acceleration_column = (
        f"{acceleration_name}_Acceleration_{growth_suffix}"
    )

    acceleration_growth_column = (
        f"{acceleration_name}_{growth_suffix}"
    )

    acceleration_data = growth_chart_data[
        [
            "Period",
            acceleration_growth_column,
            acceleration_column
        ]
    ].copy()

    valid_acceleration = acceleration_data.dropna(
        subset=[acceleration_column]
    ).copy()

    if not valid_acceleration.empty:

        latest_acceleration = current_growth[
            acceleration_column
        ]

        average_acceleration = valid_acceleration[
            acceleration_column
        ].mean()

        accelerating_quarters = (

            valid_acceleration[acceleration_column] > 0

        ).sum()

        decelerating_quarters = (

            valid_acceleration[acceleration_column] < 0

        ).sum()

        # ====================================================
        # ACCELERATION KPI CARDS
        # ====================================================

        a1, a2, a3, a4 = st.columns(4)

        with a1:

            st.metric(

                "Current Acceleration",

                (
                    f"{latest_acceleration:+.2f} pp"
                    if pd.notna(latest_acceleration)
                    else "N/A"
                )
            )

        with a2:

            st.metric(

                "Average Acceleration",

                f"{average_acceleration:+.2f} pp"
            )

        with a3:

            st.metric(

                "Accelerating Quarters",

                int(accelerating_quarters)
            )

        with a4:

            st.metric(

                "Decelerating Quarters",

                int(decelerating_quarters)
            )

        st.write("")

        # ====================================================
        # ACCELERATION BAR CHART
        # ====================================================

        acceleration_colors = [

            "#10B981" if value > 0

            else "#EF4444" if value < 0

            else "#94A3B8"

            for value in acceleration_data[
                acceleration_column
            ]
        ]

        fig_acceleration = go.Figure()

        fig_acceleration.add_trace(

            go.Bar(

                x=acceleration_data["Period"],

                y=acceleration_data[acceleration_column],

                marker=dict(
                    color=acceleration_colors
                ),

                text=[

                    f"{value:+.2f}"

                    if pd.notna(value)
                    and len(acceleration_data) <= 12

                    else ""

                    for value in acceleration_data[
                        acceleration_column
                    ]
                ],

                textposition="outside",

                cliponaxis=False,

                customdata=acceleration_data[
                    acceleration_growth_column
                ].to_numpy(),

                hovertemplate=(

                    "<b>%{x}</b><br><br>"

                    "Growth Rate: "
                    "%{customdata:.2f}%<br>"

                    "Acceleration: %{y:+.2f} pp"

                    "<extra></extra>"
                )
            )
        )

        fig_acceleration.add_hline(

            y=0,

            line_width=1.5,

            line_color="#475569"
        )

        fig_acceleration.update_layout(

            title=dict(

                text=(
                    f"{acceleration_metric} Momentum"
                    f" | {selected_state}"
                ),

                font=dict(
                    size=19,
                    color="#28243D"
                )
            ),

            template="plotly_white",

            height=450,

            showlegend=False,

            bargap=0.30,

            paper_bgcolor="white",

            plot_bgcolor="white",

            margin=dict(
                l=30,
                r=40,
                t=80,
                b=70
            ),

            font=dict(
                family="Arial",
                size=13,
                color="#475569"
            )
        )

        acceleration_periods = acceleration_data[
            "Period"
        ].tolist()

        acceleration_interval = max(

            1,

            int(np.ceil(len(acceleration_periods) / 12))
        )

        fig_acceleration.update_xaxes(

            title="Year and Quarter",

            tickmode="array",

            tickvals=acceleration_periods[
                ::acceleration_interval
            ],

            tickangle=-35,

            showgrid=False,

            automargin=True
        )

        fig_acceleration.update_yaxes(

            title="Change in Growth Rate (pp)",

            ticksuffix=" pp",

            gridcolor="#EEF0F5",

            zeroline=False
        )

        st.plotly_chart(

            fig_acceleration,

            width="stretch",

            key="growth_acceleration_chart",

            config={
                "displaylogo": False
            }
        )

        st.caption(

            "🟢 Accelerating growth     |     "
            "🔴 Decelerating growth     |     "
            "pp = percentage points"
        )

        # ====================================================
        # AUTOMATIC MOMENTUM CLASSIFICATION
        # ====================================================

        current_metric_growth = current_growth[
            acceleration_growth_column
        ]

        if pd.notna(latest_acceleration):

            if (
                current_metric_growth > 0
                and latest_acceleration > 0
            ):

                momentum_status = "Accelerating Growth"

                momentum_action = (
                    "Investigate the drivers of increasing "
                    "growth and evaluate whether the market "
                    "can support further expansion."
                )

            elif (
                current_metric_growth > 0
                and latest_acceleration < 0
            ):

                momentum_status = "Growth Slowdown"

                momentum_action = (
                    "The market is still growing, but at a "
                    "slower rate. Investigate saturation, "
                    "seasonality and engagement trends."
                )

            elif (
                current_metric_growth < 0
                and latest_acceleration > 0
            ):

                momentum_status = "Potential Recovery"

                momentum_action = (
                    "The market is contracting at a slower "
                    "rate. Monitor subsequent quarters "
                    "for evidence of recovery."
                )

            elif (
                current_metric_growth < 0
                and latest_acceleration < 0
            ):

                momentum_status = "Deepening Contraction"

                momentum_action = (
                    "Investigate declining market activity "
                    "and identify potential acquisition "
                    "or retention issues."
                )

            else:

                momentum_status = "Stable or Flat Momentum"

                momentum_action = (
                    "Monitor upcoming quarters for "
                    "changes in market direction."
                )

            st.markdown(

                f"""
                <div class="insight-box">

                <b>📊 Growth Momentum — {momentum_status}</b>

                <br><br>

                {acceleration_metric} in
                <b>{selected_state}</b> is currently
                <b>{current_metric_growth:+.2f}%</b>.

                The growth rate changed by
                <b>{latest_acceleration:+.2f}
                percentage points</b>
                compared with the previous quarter.

                <br><br>

                <b>Recommended Action</b><br>

                {momentum_action}

                </div>
                """,

                unsafe_allow_html=True
            )

    else:

        st.info(
            "Insufficient historical data to calculate "
            "growth acceleration."
        )

    st.divider()

    # ========================================================
    # EMERGING MARKET IDENTIFICATION
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'Emerging Market Identification</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Discover markets demonstrating strong transaction "
        "growth, improving momentum and user adoption."
    )

    # ========================================================
    # PREPARE STATE-WISE HISTORICAL DATA
    # ========================================================

    emerging_transactions = (

        transactions.groupby(

            ["State", "Year", "Quarter"]

        )["Transaction_Count"].sum(min_count=1)
    )

    emerging_users = (

        users.groupby(

            ["State", "Year", "Quarter"]

        )["Registered_Users"].sum(min_count=1)
    )

    emerging_merchants = (

        merchants.groupby(

            ["State", "Year", "Quarter"]

        )["Registered_Merchants"].sum(min_count=1)
    )

    emerging_data = pd.concat(

        [
            emerging_transactions,
            emerging_users,
            emerging_merchants
        ],

        axis=1

    ).reset_index()

    emerging_data["Quarter_Index"] = (

        emerging_data["Year"] * 4
        + emerging_data["Quarter"] - 1

    )

    emerging_data = emerging_data[

        emerging_data["Quarter_Index"] <= selected_index

    ].copy()

    emerging_lag = 1 if growth_suffix == "QoQ" else 4

    # Complete calendar for valid comparisons

    emerging_calendar = list(

        range(

            int(selected_index) - emerging_lag - 1,

            int(selected_index) + 1
        )
    )

    emerging_states = sorted(
        emerging_data["State"].unique()
    )

    emerging_index = pd.MultiIndex.from_product(

        [emerging_states, emerging_calendar],

        names=["State", "Quarter_Index"]
    )

    emerging_data = (

        emerging_data

        .set_index(["State", "Quarter_Index"])

        .reindex(emerging_index)

        .reset_index()
    )

    # ========================================================
    # CALCULATE STATE-WISE GROWTH AND ACCELERATION
    # ========================================================

    emerging_metrics = {

        "Transaction_Count": "Transaction",

        "Registered_Users": "User",

        "Registered_Merchants": "Merchant"
    }

    for column, name in emerging_metrics.items():

        previous_values = (

            emerging_data.groupby("State")[column]

            .shift(emerging_lag)

            .replace(0, np.nan)
        )

        emerging_data[f"{name}_Growth"] = (

            (
                emerging_data[column]
                / previous_values
            ) - 1

        ) * 100

        emerging_data[f"{name}_Acceleration"] = (

            emerging_data.groupby("State")[
                f"{name}_Growth"
            ].diff()
        )

    emerging_data["Growth_Gap"] = (

        emerging_data["User_Growth"]
        - emerging_data["Merchant_Growth"]
    )

    # ========================================================
    # NATIONAL GROWTH BENCHMARKS
    # ========================================================

    national_history = (

        emerging_data.groupby("Quarter_Index")[

            [
                "Transaction_Count",
                "Registered_Users",
                "Registered_Merchants"
            ]

        ].sum(min_count=len(emerging_states))
    )

    national_growth_rates = (

        national_history

        .div(
            national_history
            .shift(emerging_lag)
            .replace(0, np.nan)
        )

        .sub(1)

        .mul(100)
    )

    national_transaction_growth = (

        national_growth_rates.loc[
            selected_index,
            "Transaction_Count"
        ]
    )

    national_user_growth = (

        national_growth_rates.loc[
            selected_index,
            "Registered_Users"
        ]
    )

    # Current quarter data

    emerging_current = emerging_data[

        emerging_data["Quarter_Index"] == selected_index

    ].copy()

    emerging_current = emerging_current.dropna(

        subset=[

            "Transaction_Growth",
            "Transaction_Acceleration",
            "User_Growth",
            "Merchant_Growth",
            "Growth_Gap"
        ]
    ).copy()

    # ========================================================
    # EMERGING MARKET CLASSIFICATION
    # ========================================================

    if (

        not emerging_current.empty

        and pd.notna(national_transaction_growth)

        and pd.notna(national_user_growth)

    ):

        emerging_conditions = [

            (
                (
                    emerging_current["Transaction_Growth"]
                    > max(national_transaction_growth, 0)
                )
                &
                (
                    emerging_current[
                        "Transaction_Acceleration"
                    ] > 0
                )
                &
                (
                    emerging_current["User_Growth"]
                    > max(national_user_growth, 0)
                )
            ),

            (
                (
                    emerging_current["Transaction_Growth"]
                    > 0
                )
                &
                (
                    emerging_current[
                        "Transaction_Acceleration"
                    ] > 0
                )
            ),

            (
                (
                    emerging_current["Transaction_Growth"]
                    > 0
                )
                &
                (
                    emerging_current[
                        "Transaction_Acceleration"
                    ] < 0
                )
            ),

            (
                emerging_current["Transaction_Growth"]
                < 0
            )
        ]

        emerging_labels = [

            "Emerging Market",

            "Gaining Momentum",

            "Growth Slowdown",

            "Contracting Market"
        ]

        emerging_current["Market_Status"] = np.select(

            emerging_conditions,

            emerging_labels,

            default="Stable / Flat"
        )

        # ====================================================
        # GROWTH STATUS KPI CARDS
        # ====================================================

        market_status_counts = (

            emerging_current["Market_Status"]
            .value_counts()
        )

        e1, e2, e3, e4 = st.columns(4)

        with e1:

            st.metric(

                "Emerging Markets",

                int(
                    market_status_counts.get(
                        "Emerging Market", 0
                    )
                )
            )

        with e2:

            st.metric(

                "Gaining Momentum",

                int(
                    market_status_counts.get(
                        "Gaining Momentum", 0
                    )
                )
            )

        with e3:

            st.metric(

                "Growth Slowdown",

                int(
                    market_status_counts.get(
                        "Growth Slowdown", 0
                    )
                )
            )

        with e4:

            st.metric(

                "Contracting Markets",

                int(
                    market_status_counts.get(
                        "Contracting Market", 0
                    )
                )
            )

        st.caption(

            f"National transaction growth: "
            f"{national_transaction_growth:+.2f}%  |  "

            f"National user growth: "
            f"{national_user_growth:+.2f}%  |  "

            f"Stable / flat markets: "
            f"{market_status_counts.get('Stable / Flat', 0)}"
        )

        st.write("")

        # ====================================================
        # INTERACTIVE EMERGING MARKET BUBBLE CHART
        # ====================================================

        emerging_colors = {

            "Emerging Market": "#6739B7",

            "Gaining Momentum": "#10B981",

            "Growth Slowdown": "#F59E0B",

            "Contracting Market": "#EF4444",

            "Stable / Flat": "#94A3B8"
        }

        emerging_size_options = {

            "Registered Users": "Registered_Users",

            "Total Transactions": "Transaction_Count",

            "Registered Merchants": "Registered_Merchants"
        }

        emerging_size = st.selectbox(

            "Select Bubble Size",

            list(emerging_size_options.keys()),

            key="emerging_market_bubble_size"
        )

        fig_emerging = px.scatter(

            emerging_current,

            x="Transaction_Growth",

            y="Transaction_Acceleration",

            size=emerging_size_options[emerging_size],

            color="Market_Status",

            color_discrete_map=emerging_colors,

            hover_name="State",

            hover_data={

                "Transaction_Growth": ":.2f",

                "Transaction_Acceleration": ":.2f",

                "User_Growth": ":.2f",

                "Merchant_Growth": ":.2f",

                "Growth_Gap": ":.2f",

                "Registered_Users": ":,.0f",

                "Registered_Merchants": ":,.0f",

                "Transaction_Count": ":,.0f"
            },

            labels={

                "Transaction_Growth":
                    "Transaction Growth (%)",

                "Transaction_Acceleration":
                    "Growth Acceleration (pp)",

                "Market_Status":
                    "Market Status",

                "User_Growth":
                    "User Growth (%)",

                "Merchant_Growth":
                    "Merchant Growth (%)",

                "Growth_Gap":
                    "Growth Gap (pp)",

                "Registered_Users":
                    "Registered Users",

                "Registered_Merchants":
                    "Registered Merchants",

                "Transaction_Count":
                    "Transactions"
            },

            size_max=60,

            template="plotly_white"
        )

        fig_emerging.update_traces(

            marker=dict(

                opacity=0.80,

                sizemin=5,

                line=dict(
                    color="white",
                    width=1.5
                )
            )
        )

        # National transaction growth reference

        fig_emerging.add_vline(

            x=national_transaction_growth,

            line_width=1.5,

            line_dash="dash",

            line_color="#64748B",

            annotation_text="National Growth",

            annotation_position="top right"
        )

        # Zero acceleration reference

        fig_emerging.add_hline(

            y=0,

            line_width=1.5,

            line_dash="dash",

            line_color="#64748B"
        )

        fig_emerging.update_layout(

            title=dict(

                text=(
                    f"Emerging Market Matrix"
                    f" | {growth_suffix}"
                    f" | Q{selected_quarter} {selected_year}"
                ),

                font=dict(
                    size=19,
                    color="#28243D"
                )
            ),

            height=600,

            paper_bgcolor="white",

            plot_bgcolor="white",

            margin=dict(
                l=30,
                r=40,
                t=125,
                b=70
            ),

            legend=dict(

                orientation="h",

                yanchor="bottom",

                y=1.02,

                xanchor="center",

                x=0.5,

                title_text=""
            ),

            font=dict(
                family="Arial",
                size=12,
                color="#475569"
            )
        )

        fig_emerging.update_xaxes(

            ticksuffix="%",

            gridcolor="#EEF0F5"
        )

        fig_emerging.update_yaxes(

            ticksuffix=" pp",

            gridcolor="#EEF0F5"
        )

        st.plotly_chart(

            fig_emerging,

            width="stretch",

            key="emerging_market_matrix",

            config={
                "displaylogo": False
            }
        )

        st.caption(

            "The vertical dashed line represents national "
            "transaction growth. The horizontal dashed line "
            "represents zero growth acceleration. "
            "Small bubbles are enlarged for visibility."

        )

        # ====================================================
        # EMERGING MARKET RANKING
        # ====================================================

        st.markdown("#### Emerging Market Watchlist")

        emerging_candidates = emerging_current[

            emerging_current["Market_Status"]
            == "Emerging Market"

        ].copy()

        emerging_candidates = (

            emerging_candidates.sort_values(

                by=[

                    "Transaction_Acceleration",

                    "Transaction_Growth",

                    "State"
                ],

                ascending=[False, False, True]

            ).reset_index(drop=True)
        )

        emerging_candidates["Rank"] = (
            emerging_candidates.index + 1
        )

        # Expansion screening

        emerging_candidates["Expansion_Signal"] = np.where(

            emerging_candidates["Growth_Gap"] > 0,

            "Investigate Merchant Expansion",

            "Monitor Market Growth"
        )

        if not emerging_candidates.empty:

            emerging_table = emerging_candidates[
                [
                    "Rank",
                    "State",
                    "Transaction_Growth",
                    "Transaction_Acceleration",
                    "User_Growth",
                    "Merchant_Growth",
                    "Growth_Gap",
                    "Expansion_Signal"
                ]
            ].copy()

            emerging_table = emerging_table.rename(

                columns={

                    "Transaction_Growth":
                        "Transaction Growth (%)",

                    "Transaction_Acceleration":
                        "Acceleration (pp)",

                    "User_Growth":
                        "User Growth (%)",

                    "Merchant_Growth":
                        "Merchant Growth (%)",

                    "Growth_Gap":
                        "Growth Gap (pp)",

                    "Expansion_Signal":
                        "Recommended Action"
                }
            )

            st.dataframe(

                emerging_table.round(2),

                width="stretch",

                hide_index=True
            )

        else:

            st.info(

                "No markets meet all emerging market "
                "criteria for this quarter."
            )

        # ====================================================
        # STRATEGIC BUSINESS RECOMMENDATIONS
        # ====================================================

        st.divider()

        st.markdown(
            '<div class="section-title">'
            'Strategic Growth Recommendations</div>',
            unsafe_allow_html=True
        )

        expansion_candidates = emerging_candidates[

            emerging_candidates["Growth_Gap"] > 0

        ].copy()

        slowdown_candidates = emerging_current[

            emerging_current["Market_Status"]
            == "Growth Slowdown"

        ].sort_values(
            "Transaction_Acceleration"
        )

        contraction_candidates = emerging_current[

            emerging_current["Market_Status"]
            == "Contracting Market"

        ].sort_values(
            "Transaction_Growth"
        )

        momentum_candidates = emerging_current[

            emerging_current["Market_Status"]
            == "Gaining Momentum"

        ].sort_values(

            "Transaction_Acceleration",

            ascending=False
        )

        # ====================================================
        # RECOMMENDATION CARD FUNCTION
        # ====================================================

        def growth_recommendation_card(
            title,
            dataset,
            description,
            action
        ):

            market_names = ", ".join(

                dataset["State"].head(5).tolist()
            )

            if not market_names:

                market_names = (
                    "No qualifying markets this quarter."
                )

            st.markdown(

                f"""
                <div class="insight-box">

                <b>{title}</b>

                <br><br>

                <b>{len(dataset)} qualifying markets</b>

                <br><br>

                {description}

                <br><br>

                <b>Markets to monitor</b><br>

                {market_names}

                <br><br>

                <b>Suggested Action</b><br>

                {action}

                </div>
                """,

                unsafe_allow_html=True
            )

        recommendation_col1, recommendation_col2 = (
            st.columns(2)
        )

        with recommendation_col1:

            growth_recommendation_card(

                "🎯 Expansion Opportunity",

                expansion_candidates,

                "Strong transaction growth, positive "
                "acceleration and faster user growth "
                "than merchant growth.",

                "Evaluate district-level merchant gaps "
                "and simulate acquisition budgets."
            )

        with recommendation_col2:

            growth_recommendation_card(

                "📈 Growth Momentum",

                momentum_candidates,

                "Markets with positive and accelerating "
                "transaction growth that have not met "
                "every emerging market criterion.",

                "Investigate growth drivers and monitor "
                "whether momentum continues."
            )

        st.write("")

        recommendation_col3, recommendation_col4 = (
            st.columns(2)
        )

        with recommendation_col3:

            growth_recommendation_card(

                "⚠️ Growth Slowdown",

                slowdown_candidates,

                "Transaction volumes are growing at "
                "a slower rate than previously.",

                "Review seasonality, user activity and "
                "merchant engagement before investing."
            )

        with recommendation_col4:

            growth_recommendation_card(

                "🔍 Market Contraction",

                contraction_candidates,

                "Transaction growth is currently negative "
                "for the selected comparison period.",

                "Investigate potential causes and evaluate "
                "targeted recovery initiatives."
            )

        st.write("")

        # ====================================================
        # DOWNLOAD COMPLETE GROWTH INTELLIGENCE REPORT
        # ====================================================

        with st.expander(
            "View Complete State Growth Intelligence Report"
        ):

            growth_report = emerging_current[
                [
                    "State",
                    "Transaction_Count",
                    "Registered_Users",
                    "Registered_Merchants",
                    "Transaction_Growth",
                    "User_Growth",
                    "Merchant_Growth",
                    "Transaction_Acceleration",
                    "User_Acceleration",
                    "Merchant_Acceleration",
                    "Growth_Gap",
                    "Market_Status"
                ]
            ].copy()

            growth_report = growth_report.sort_values(

                "Transaction_Acceleration",

                ascending=False
            )

            growth_report = growth_report.rename(

                columns={

                    "Transaction_Count":
                        "Total Transactions",

                    "Registered_Users":
                        "Registered Users",

                    "Registered_Merchants":
                        "Registered Merchants",

                    "Transaction_Growth":
                        "Transaction Growth (%)",

                    "User_Growth":
                        "User Growth (%)",

                    "Merchant_Growth":
                        "Merchant Growth (%)",

                    "Transaction_Acceleration":
                        "Transaction Acceleration (pp)",

                    "User_Acceleration":
                        "User Acceleration (pp)",

                    "Merchant_Acceleration":
                        "Merchant Acceleration (pp)",

                    "Growth_Gap":
                        "Growth Gap (pp)",

                    "Market_Status":
                        "Market Status"
                }
            )

            st.dataframe(

                growth_report.round(2),

                width="stretch",

                hide_index=True
            )

            st.download_button(

                label="Download Growth Intelligence Report",

                data=growth_report.to_csv(
                    index=False
                ).encode("utf-8"),

                file_name=(

                    f"Growth_Intelligence_"
                    f"{growth_suffix}_"
                    f"Q{selected_quarter}_"
                    f"{selected_year}.csv"
                ),

                mime="text/csv",

                key="download_complete_growth_intelligence"
            )

    else:

        st.info(

            "Insufficient historical data to identify "
            "emerging markets. Select a later quarter."
        )

    st.divider()

    # ========================================================
    # GROWTH ANALYTICS METHODOLOGY
    # ========================================================

    with st.expander(
        "📖 Growth Analytics Methodology & Assumptions"
    ):

        st.markdown("""

        ### 1. Quarter-on-Quarter Growth

        Measures percentage change compared with the
        immediately preceding quarter.

        ```
        QoQ Growth =
        ((Current Value / Previous Quarter Value) - 1) × 100
        ```

        ### 2. Year-on-Year Growth

        Measures percentage change compared with the
        same quarter of the previous year.

        ```
        YoY Growth =
        ((Current Value / Previous Year Value) - 1) × 100
        ```

        ### 3. Growth Acceleration

        Measures how much the growth rate has changed
        since the previous quarter.

        ```
        Acceleration =
        Current Growth Rate - Previous Growth Rate
        ```

        Expressed in percentage points.

        ### 4. Merchant Coverage Pressure

        ```
        Growth Gap =
        User Growth - Merchant Growth
        ```

        A positive gap indicates that registered user
        growth exceeds registered merchant growth.

        ### 5. Emerging Market Criteria

        A market must satisfy all three conditions.

        - Positive transaction growth above national growth.
        - Positive transaction growth acceleration.
        - Positive user growth above national user growth.

        ### 6. Expansion Screening

        Emerging markets with a positive user–merchant
        growth gap are flagged for further investigation.

        ### 7. Limitations

        - Growth rates may be affected by seasonality.
        - Small initial values can produce extreme growth rates.
        - Registered accounts may include inactive accounts.
        - Emerging market classification is rule-based.
        - Historical growth does not guarantee future growth.
        - Recommendations require commercial validation.

        """)

    st.caption(

        "Source — PhonePe Pulse | "
        "Growth rates calculated using historical quarterly data | "
        "Independent analytical framework."

    )

    st.divider()

    # ============================================================
# OPPORTUNITY EXPLORER
# ============================================================

elif page == "Opportunity Explorer":

    import re
    from pathlib import Path

    st.markdown(
        '<div class="dashboard-title">'
        'Opportunity Explorer</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Discover high-potential districts, evaluate merchant "
        "expansion opportunities and explore data-driven "
        "market recommendations."
    )

    st.divider()

    # ========================================================
    # LOAD DAY 3 SCORING DATASETS
    # ========================================================

    scoring_dir = (
        Path(__file__).resolve().parent
        / "Data"
        / "Results"
        / "Scoring"
    )

    @st.cache_data(show_spinner=False)
    def load_opportunity_file(path, modified_time):
        return pd.read_csv(path)

    def read_scoring_file(filename):

        path = scoring_dir / filename

        if path.exists():

            return load_opportunity_file(
                str(path),
                path.stat().st_mtime_ns
            )

        return pd.DataFrame()

    opportunity = read_scoring_file(
        "district_opportunity_scores.csv"
    )

    district_stability = read_scoring_file(
        "district_stability.csv"
    )

    expansion_candidates = read_scoring_file(
        "expansion_candidates.csv"
    )

    expansion_watchlist = read_scoring_file(
        "expansion_watchlist.csv"
    )

    robust_districts = read_scoring_file(
        "robust_districts.csv"
    )

    robust_state_summary = read_scoring_file(
        "robust_state_summary.csv"
    )

    stable_candidates = read_scoring_file(
        "stable_candidates.csv"
    )

    if opportunity.empty:

        st.error(
            "District opportunity scores could not be loaded."
        )

        st.code(str(scoring_dir))

        st.stop()

    opportunity = opportunity.copy()

    # ========================================================
    # AUTOMATIC COLUMN DETECTION
    # ========================================================

    def clean_column_name(name):

        return re.sub(
            r"[^a-z0-9]",
            "",
            str(name).lower()
        )

    def detect_column(df, candidates):

        available = {
            clean_column_name(col): col
            for col in df.columns
        }

        for candidate in candidates:

            key = clean_column_name(candidate)

            if key in available:

                return available[key]

        return None

    column_mapping = {

        "State": [
            "State",
            "State_Name"
        ],

        "District": [
            "District",
            "District_Name"
        ],

        "Score": [
            "Opportunity_Score",
            "Market_Opportunity_Score",
            "District_Opportunity_Score",
            "Final_Opportunity_Score",
            "Weighted_Score",
            "Final_Score",
            "Score"
        ],

        "Priority": [
            "Priority",
            "Priority_Level",
            "Priority_Category",
            "Expansion_Priority",
            "Priority_Segment",
            "Opportunity_Category",
            "Opportunity_Tier",
            "Priority_Tier"
        ],

        "Users": [
            "Registered_Users",
            "Total_Users",
            "Users"
        ],

        "Merchants": [
            "Registered_Merchants",
            "Total_Merchants",
            "Merchants"
        ],

        "Transactions": [
            "Transaction_Count",
            "Total_Transactions",
            "Transactions"
        ],

        "Merchant Gap": [
            "National_Additional_Merchants",
            "Additional_Merchants",
            "Merchant_Gap"
        ],

        "Coverage Gap": [
            "National_Merchant_Gap_Pct",
            "Merchant_Gap_Pct",
            "Coverage_Gap_Pct"
        ],

        "User Growth": [
            "User_YoY_Growth",
            "User_YoY_Growth_Pct",
            "User_Growth_YoY",
            "User_YoY",
            "User_Growth_Pct",
            "User_Growth"
        ],

        "Activity": [
            "Transactions_Per_User",
            "Transaction_Per_User"
        ],

        "Recommendation": [
            "Recommendation",
            "Expansion_Recommendation",
            "Recommended_Action",
            "Strategic_Recommendation"
        ]
    }

    detected = {

        label: detect_column(opportunity, candidates)

        for label, candidates in column_mapping.items()
    }

    # Manual fallback for required columns

    for label in ["State", "District", "Score"]:

        if detected[label] is None:

            detected[label] = st.selectbox(

                f"Select the column containing {label}",

                options=list(opportunity.columns),

                index=None,

                key=f"opportunity_mapping_{label}"
            )

    if any(
        detected[label] is None
        for label in ["State", "District", "Score"]
    ):

        st.info(
            "Select the required columns to continue."
        )

        st.stop()

    # Optional column mapping

    missing_optional = [

        label for label, column in detected.items()

        if column is None
    ]

    if missing_optional:

        with st.expander(
            "Configure additional dataset columns"
        ):

            for label in missing_optional:

                detected[label] = st.selectbox(

                    f"Column for {label}",

                    options=list(opportunity.columns),

                    index=None,

                    key=f"optional_opportunity_{label}"
                )

    assigned_columns = [
        col for col in detected.values()
        if col is not None
    ]

    if len(assigned_columns) != len(set(assigned_columns)):

        st.error(
            "Please select a different source column "
            "for each metric."
        )

        st.stop()

    opportunity = opportunity.rename(

        columns={

            source: label

            for label, source in detected.items()

            if source is not None
        }
    )

    # ========================================================
    # DATA CLEANING
    # ========================================================

    opportunity["Score"] = pd.to_numeric(

        opportunity["Score"],

        errors="coerce"
    )

    opportunity = opportunity.dropna(
        subset=["State", "District", "Score"]
    ).copy()

    opportunity = opportunity[
        np.isfinite(opportunity["Score"])
    ].copy()

    opportunity["State"] = (
        opportunity["State"].astype(str).str.strip()
    )

    opportunity["District"] = (
        opportunity["District"].astype(str).str.strip()
    )

    numeric_opportunity_columns = [

        "Users",
        "Merchants",
        "Transactions",
        "Merchant Gap",
        "Coverage Gap",
        "User Growth",
        "Activity"
    ]

    for column in numeric_opportunity_columns:

        if column in opportunity.columns:

            opportunity[column] = pd.to_numeric(

                opportunity[column],

                errors="coerce"
            )

    # ========================================================
    # CHECK SCORING PERIOD
    # ========================================================

    year_column = detect_column(
        opportunity, ["Year"]
    )

    quarter_column = detect_column(
        opportunity, ["Quarter"]
    )

    scoring_period = "Saved opportunity scoring snapshot"

    if year_column and quarter_column:

        opportunity[year_column] = pd.to_numeric(
            opportunity[year_column],
            errors="coerce"
        )

        opportunity[quarter_column] = pd.to_numeric(
            opportunity[quarter_column],
            errors="coerce"
        )

        available_periods = (

            opportunity[
                [year_column, quarter_column]
            ]

            .dropna()

            .drop_duplicates()

            .sort_values(
                [year_column, quarter_column],
                ascending=False
            )
        )

        if available_periods.empty:

            st.error("No valid scoring periods found.")

            st.stop()

        if len(available_periods) == 1:

            score_year = int(
                available_periods.iloc[0][year_column]
            )

            score_quarter = int(
                available_periods.iloc[0][quarter_column]
            )

        else:

            score_year = selected_year

            score_quarter = selected_quarter

        opportunity = opportunity[

            (opportunity[year_column] == score_year)

            &

            (opportunity[quarter_column] == score_quarter)

        ].copy()

        scoring_period = (
            f"Q{score_quarter} {score_year}"
        )

    if opportunity.empty:

        st.warning(
            "No opportunity scores are available "
            "for the selected period."
        )

        st.stop()

    if opportunity.duplicated(
        ["State", "District"]
    ).any():

        st.error(
            "Multiple scores were found for the same "
            "state and district. Check the scoring dataset."
        )

        st.stop()

    opportunity["Location"] = (

        opportunity["District"]

        + ", "

        + opportunity["State"]
    )

    # ========================================================
    # MATCH SAVED RECOMMENDATIONS
    # ========================================================

    def district_membership(main_df, reference_df):

        ref_state = detect_column(
            reference_df,
            ["State", "State_Name"]
        )

        ref_district = detect_column(
            reference_df,
            ["District", "District_Name"]
        )

        if not ref_state or not ref_district:

            return pd.Series(
                False, index=main_df.index
            )

        ref = reference_df.copy()

        ref_year = detect_column(ref, ["Year"])

        ref_quarter = detect_column(ref, ["Quarter"])

        if (
            ref_year and ref_quarter
            and year_column and quarter_column
        ):

            ref = ref[

                (
                    pd.to_numeric(
                        ref[ref_year], errors="coerce"
                    ) == score_year
                )

                &

                (
                    pd.to_numeric(
                        ref[ref_quarter], errors="coerce"
                    ) == score_quarter
                )
            ]

        reference_keys = set(

            zip(

                ref[ref_state]
                .astype(str).str.strip().str.lower(),

                ref[ref_district]
                .astype(str).str.strip().str.lower()
            )
        )

        return pd.Series(

            [

                (state.lower(), district.lower())
                in reference_keys

                for state, district in zip(

                    main_df["State"],
                    main_df["District"]
                )
            ],

            index=main_df.index
        )

    opportunity["Robust"] = district_membership(
        opportunity,
        robust_districts
    )

    opportunity["Stable"] = district_membership(
        opportunity,
        stable_candidates
    )

    opportunity["Expansion Candidate"] = (
        district_membership(
            opportunity,
            expansion_candidates
        )
    )

    opportunity["Watchlist"] = district_membership(
        opportunity,
        expansion_watchlist
    )

    # National ranking before applying filters

    opportunity = opportunity.sort_values(

        ["Score", "State", "District"],

        ascending=[False, True, True]

    ).reset_index(drop=True)

    opportunity["National Rank"] = (
        opportunity.index + 1
    )

    # ========================================================
    # INTERACTIVE FILTERS
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'District Opportunity Intelligence</div>',
        unsafe_allow_html=True
    )

    st.caption(
        f"Scoring period — {scoring_period}"
    )

    if year_column and quarter_column:

        if (
            score_year != selected_year
            or score_quarter != selected_quarter
        ):

            st.info(

                f"Opportunity scores are available for "
                f"{scoring_period}. This page displays "
                "that saved scoring period."
            )

    else:

        st.caption(
            "The scoring file has no explicit year and quarter. "
            "The sidebar date filters do not change this snapshot."
        )

    filter1, filter2, filter3 = st.columns(3)

    with filter1:

        opportunity_states = [

            "All India"

        ] + sorted(
            opportunity["State"].unique().tolist()
        )

        if selected_state == "All India":

            opportunity_state = st.selectbox(

                "Select State",

                opportunity_states,

                key="opportunity_state_filter"
            )

        else:

            opportunity_state = selected_state

            st.markdown(
                f"**Selected State**  \n{selected_state}"
            )

    with filter2:

        if "Priority" in opportunity.columns:

            priority_options = sorted(

                opportunity["Priority"]
                .dropna()
                .astype(str)
                .unique()
                .tolist()
            )

            selected_priority = st.selectbox(

                "Priority Level",

                ["All Priorities"] + priority_options,

                key="opportunity_priority_filter"
            )

        else:

            selected_priority = "All Priorities"

            st.caption(
                "Priority column unavailable."
            )

    with filter3:

        opportunity_limit = st.selectbox(

            "Display Top Districts",

            [10, 20, 30, 50, "All"],

            index=1,

            key="opportunity_top_n"
        )

    filter4, filter5 = st.columns([2, 1])

    with filter4:

        minimum_score = float(
            opportunity["Score"].min()
        )

        maximum_score = float(
            opportunity["Score"].max()
        )

        if maximum_score > minimum_score:

            selected_score = st.slider(

                "Minimum Opportunity Score",

                min_value=minimum_score,

                max_value=maximum_score,

                value=minimum_score,

                format="%.3f",

                key="minimum_opportunity_score"
            )

        else:

            selected_score = minimum_score

    with filter5:

        recommendation_filter = st.selectbox(

            "Recommendation Type",

            [
                "All Districts",
                "Expansion Candidates",
                "Robust Districts",
                "Stable Candidates",
                "Watchlist"
            ],

            key="recommendation_type_filter"
        )

    # ========================================================
    # APPLY FILTERS
    # ========================================================

    filtered_opportunity = opportunity.copy()

    if opportunity_state != "All India":

        filtered_opportunity = filtered_opportunity[

            filtered_opportunity["State"]
            == opportunity_state

        ]

    if selected_priority != "All Priorities":

        filtered_opportunity = filtered_opportunity[

            filtered_opportunity["Priority"]
            .astype(str) == selected_priority

        ]

    filtered_opportunity = filtered_opportunity[

        filtered_opportunity["Score"] >= selected_score

    ].copy()

    recommendation_columns = {

        "Expansion Candidates": "Expansion Candidate",

        "Robust Districts": "Robust",

        "Stable Candidates": "Stable",

        "Watchlist": "Watchlist"
    }

    if recommendation_filter != "All Districts":

        recommendation_column = recommendation_columns[
            recommendation_filter
        ]

        filtered_opportunity = filtered_opportunity[
            filtered_opportunity[recommendation_column]
        ].copy()

    if filtered_opportunity.empty:

        st.warning(
            "No districts match these filters. "
            "Try changing the state, score or priority."
        )

        st.stop()

    filtered_opportunity = (

        filtered_opportunity

        .sort_values("National Rank")

        .reset_index(drop=True)
    )

    filtered_opportunity["Filtered Rank"] = (
        filtered_opportunity.index + 1
    )

    if opportunity_limit == "All":

        top_opportunity = filtered_opportunity.copy()

    else:

        top_opportunity = filtered_opportunity.head(
            int(opportunity_limit)
        ).copy()

    # ========================================================
    # OPPORTUNITY KPI CARDS
    # ========================================================

    st.divider()

    op1, op2, op3, op4 = st.columns(4)

    with op1:

        st.metric(

            "Eligible Districts",

            len(filtered_opportunity)
        )

    with op2:

        st.metric(

            "Average Opportunity Score",

            f"{filtered_opportunity['Score'].mean():.2f}"
        )

    with op3:

        st.metric(

            "Highest Opportunity Score",

            f"{filtered_opportunity['Score'].max():.2f}"
        )

    with op4:

        st.metric(

            "Robust Districts",

            int(filtered_opportunity["Robust"].sum()),

            help=(
                "Districts appearing in the saved "
                "robust district recommendations."
            )
        )

    st.write("")

    # ========================================================
    # DYNAMIC OPPORTUNITY INSIGHT
    # ========================================================

    best_district = filtered_opportunity.iloc[0]

    top_locations = ", ".join(

        top_opportunity["Location"]
        .head(3)
        .tolist()
    )

    st.markdown(

        f"""
        <div class="insight-box">

        <b>🎯 District Expansion Intelligence</b>

        <br><br>

        <b>{best_district['Location']}</b>
        has the highest opportunity score among
        the selected districts.

        <br><br>

        <b>Opportunity Score</b>
        — {best_district['Score']:.2f}

        <br>

        <b>National Rank</b>
        — #{int(best_district['National Rank'])}

        <br><br>

        <b>Leading districts for investigation</b>

        <br>

        {top_locations}

        </div>
        """,

        unsafe_allow_html=True
    )

    st.divider()

    # ========================================================
    # TOP DISTRICT OPPORTUNITY RANKING
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'District Opportunity Rankings</div>',
        unsafe_allow_html=True
    )

    # Limit chart height for large selections

    ranking_plot = (

        top_opportunity.head(50)

        .sort_values("Score")
        .copy()
    )

    ranking_plot["Chart_Color"] = np.where(

        ranking_plot["Robust"],

        "#14B8A6",

        "#6739B7"
    )

    fig_opportunity = go.Figure()

    fig_opportunity.add_trace(

        go.Bar(

            x=ranking_plot["Score"],

            y=ranking_plot["Location"],

            orientation="h",

            marker=dict(
                color=ranking_plot["Chart_Color"]
            ),

            text=ranking_plot["Score"].map(
                lambda x: f"{x:.2f}"
            ),

            textposition="outside",

            cliponaxis=False,

            customdata=ranking_plot[
                [
                    "National Rank",
                    "Filtered Rank",
                    "Robust",
                    "Expansion Candidate"
                ]
            ].to_numpy(),

            hovertemplate=(

                "<b>%{y}</b><br><br>"

                "Opportunity Score: %{x:.2f}<br>"

                "National Rank: %{customdata[0]}<br>"

                "Filtered Rank: %{customdata[1]}<br>"

                "Robust: %{customdata[2]}<br>"

                "Expansion Candidate: %{customdata[3]}"

                "<extra></extra>"
            )
        )
    )

    fig_opportunity.update_layout(

        title=dict(

            text=(
                f"Top {len(ranking_plot)} Districts"
                f" | {opportunity_state}"
            ),

            font=dict(
                size=19,
                color="#28243D"
            )
        ),

        template="plotly_white",

        height=max(
            450,
            len(ranking_plot) * 34 + 130
        ),

        bargap=0.30,

        showlegend=False,

        paper_bgcolor="white",

        plot_bgcolor="white",

        margin=dict(
            l=30,
            r=85,
            t=75,
            b=55
        ),

        font=dict(
            family="Arial",
            size=13,
            color="#475569"
        )
    )

    fig_opportunity.update_xaxes(

        title="Opportunity Score",

        gridcolor="#EEF0F5",

        rangemode="tozero"
    )

    fig_opportunity.update_yaxes(

        title="",

        automargin=True,

        showgrid=False
    )

    st.plotly_chart(

        fig_opportunity,

        width="stretch",

        key="district_opportunity_ranking",

        config={
            "displaylogo": False
        }
    )

    st.caption(

        "🟣 Scored district     |     "
        "🟢 Robust recommendation     |     "
        "Chart displays up to 50 districts."
    )

    st.divider()

    # ========================================================
    # OPPORTUNITY SCORE DISTRIBUTION
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'Opportunity Score Distribution</div>',
        unsafe_allow_html=True
    )

    dist_col1, dist_col2 = st.columns(2)

    with dist_col1:

        fig_score_distribution = px.histogram(

            filtered_opportunity,

            x="Score",

            nbins=25,

            color_discrete_sequence=["#6739B7"],

            template="plotly_white",

            title="Distribution of Opportunity Scores"
        )

        fig_score_distribution.add_vline(

            x=filtered_opportunity["Score"].median(),

            line_dash="dash",

            line_color="#EF4444",

            annotation_text="Median"
        )

        fig_score_distribution.update_layout(

            height=400,

            bargap=0.08,

            xaxis_title="Opportunity Score",

            yaxis_title="Number of Districts",

            margin=dict(
                l=20,
                r=20,
                t=70,
                b=40
            )
        )

        st.plotly_chart(

            fig_score_distribution,

            width="stretch",

            key="opportunity_distribution_chart"
        )

    with dist_col2:

        if "Priority" in filtered_opportunity.columns:

            priority_distribution = (

                filtered_opportunity["Priority"]

                .fillna("Unclassified")

                .value_counts()

                .rename_axis("Priority")

                .reset_index(name="Districts")
            )

            fig_priority = px.pie(

                priority_distribution,

                names="Priority",

                values="Districts",

                hole=0.60,

                title="District Priority Distribution",

                color_discrete_sequence=[

                    "#6739B7",
                    "#14B8A6",
                    "#F59E0B",
                    "#3B82F6",
                    "#94A3B8"
                ]
            )

            fig_priority.update_layout(

                height=400,

                legend=dict(
                    orientation="h",
                    y=-0.15
                ),

                margin=dict(
                    l=20,
                    r=20,
                    t=70,
                    b=50
                )
            )

            st.plotly_chart(

                fig_priority,

                width="stretch",

                key="opportunity_priority_distribution"
            )

        else:

            st.markdown("#### Score Statistics")

            st.dataframe(

                filtered_opportunity["Score"]
                .describe()
                .round(3),

                width="stretch"
            )

    st.divider()

    # ========================================================
    # DISTRICT OPPORTUNITY BUBBLE CHART
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'District Opportunity Matrix</div>',
        unsafe_allow_html=True
    )

    available_features = [

        col for col in [

            "Coverage Gap",
            "User Growth",
            "Activity",
            "Users",
            "Merchants",
            "Transactions",
            "Merchant Gap"

        ]

        if col in filtered_opportunity.columns

        and filtered_opportunity[col].notna().any()
    ]

    if available_features:

        matrix1, matrix2 = st.columns(2)

        with matrix1:

            opportunity_x = st.selectbox(

                "Select X-Axis Metric",

                available_features,

                key="opportunity_matrix_x"
            )

        size_features = [

            col for col in [

                "Users",
                "Transactions",
                "Merchants",
                "Merchant Gap"

            ]

            if col in available_features

            and filtered_opportunity[col].max() > 0
        ]

        with matrix2:

            opportunity_size = st.selectbox(

                "Bubble Size",

                ["Uniform Size"] + size_features,

                index=1 if size_features else 0,

                key="opportunity_matrix_size"
            )

        opportunity_plot = filtered_opportunity.dropna(

            subset=[opportunity_x]

        ).copy()

        scatter_arguments = {}

        if opportunity_size != "Uniform Size":

            opportunity_plot = opportunity_plot.dropna(
                subset=[opportunity_size]
            )

            opportunity_plot = opportunity_plot[
                opportunity_plot[opportunity_size] >= 0
            ].copy()

            if opportunity_plot[opportunity_size].max() > 0:

                scatter_arguments["size"] = opportunity_size

        if not opportunity_plot.empty:

            opportunity_plot["Recommendation"] = np.where(

                opportunity_plot["Robust"],

                "Robust Recommendation",

                "Other Scored Districts"
            )

            fig_opportunity_matrix = px.scatter(

                opportunity_plot,

                x=opportunity_x,

                y="Score",

                color="Recommendation",

                hover_name="Location",

                hover_data=[
                    "National Rank",
                    "Expansion Candidate"
                ],

                size_max=50,

                color_discrete_map={

                    "Robust Recommendation": "#14B8A6",

                    "Other Scored Districts": "#6739B7"
                },

                template="plotly_white",

                **scatter_arguments
            )

            fig_opportunity_matrix.update_traces(

                marker=dict(

                    opacity=0.70,

                    sizemin=4,

                    line=dict(
                        color="white",
                        width=0.8
                    )
                )
            )

            fig_opportunity_matrix.add_hline(

                y=opportunity_plot["Score"].median(),

                line_dash="dash",

                line_color="#64748B",

                annotation_text="Median Score"
            )

            fig_opportunity_matrix.add_vline(

                x=opportunity_plot[opportunity_x].median(),

                line_dash="dash",

                line_color="#64748B"
            )

            fig_opportunity_matrix.update_layout(

                height=550,

                yaxis_title="Opportunity Score",

                legend=dict(

                    orientation="h",

                    y=1.08,

                    title_text=""
                ),

                margin=dict(
                    l=30,
                    r=30,
                    t=80,
                    b=60
                )
            )

            st.plotly_chart(

                fig_opportunity_matrix,

                width="stretch",

                key="district_opportunity_matrix"
            )

            st.caption(

                "Dashed lines represent the median values "
                "of the displayed districts."
            )

    else:

        st.info(
            "Map additional numeric columns using the "
            "configuration section above to enable this chart."
        )

    st.divider()

    # ========================================================
    # INDIVIDUAL DISTRICT SCORECARD
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'District Intelligence Scorecard</div>',
        unsafe_allow_html=True
    )

    selected_location = st.selectbox(

        "Search and Select a District",

        filtered_opportunity["Location"].tolist(),

        key="individual_district_selector"
    )

    district_record = filtered_opportunity[

        filtered_opportunity["Location"] == selected_location

    ].iloc[0]

    d1, d2, d3, d4 = st.columns(4)

    with d1:

        st.metric(

            "Opportunity Score",

            f"{district_record['Score']:.2f}"
        )

    with d2:

        st.metric(

            "National Rank",

            f"#{int(district_record['National Rank'])}"
        )

    with d3:

        st.metric(

            "Filtered Rank",

            f"#{int(district_record['Filtered Rank'])}"
        )

    with d4:

        st.metric(

            "Robust Recommendation",

            "Yes" if district_record["Robust"] else "No"
        )

    st.write("")

    district_metrics = [

        col for col in [

            "Users",
            "Merchants",
            "Transactions",
            "Merchant Gap",
            "Coverage Gap",
            "User Growth",
            "Activity"

        ]

        if col in filtered_opportunity.columns
        and pd.notna(district_record[col])
    ]

    for start in range(0, len(district_metrics), 4):

        metric_group = district_metrics[start:start + 4]

        district_cards = st.columns(len(metric_group))

        for card, metric in zip(
            district_cards, metric_group
        ):

            value = district_record[metric]

            if metric in [
                "Coverage Gap",
                "User Growth",
                "Activity"
            ]:

                value_text = f"{value:,.2f}"

            else:

                value_text = format_number(value)

            card.metric(metric, value_text)

    st.write("")

    # District-specific recommendations

    if district_record["Robust"]:

        district_action = (

            "This district appears in the robust recommendation "
            "dataset. Prioritise local demand validation and "
            "evaluate merchant acquisition scenarios."
        )

    elif district_record["Expansion Candidate"]:

        district_action = (

            "This district appears in the expansion candidate "
            "list. Evaluate merchant coverage and acquisition "
            "cost before committing resources."
        )

    elif district_record["Watchlist"]:

        district_action = (

            "This district is currently on the watchlist. "
            "Monitor growth and coverage trends before "
            "making an expansion decision."
        )

    else:

        district_action = (

            "Review local transaction activity, merchant "
            "availability and demand before prioritisation."
        )

    st.markdown(

        f"""
        <div class="insight-box">

        <b>📍 {selected_location}</b>

        <br><br>

        <b>Recommended Business Action</b>

        <br>

        {district_action}

        </div>
        """,

        unsafe_allow_html=True
    )

    if "Recommendation" in district_record.index:

        if pd.notna(district_record["Recommendation"]):

            st.info(
                str(district_record["Recommendation"])
            )

    st.divider()

    # ========================================================
    # STATE-WISE OPPORTUNITY ANALYSIS
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'State-wise Opportunity Landscape</div>',
        unsafe_allow_html=True
    )

    state_opportunity = (

        filtered_opportunity.groupby("State")

        .agg(

            Districts=("District", "size"),

            Average_Score=("Score", "mean"),

            Highest_Score=("Score", "max"),

            Robust_Districts=("Robust", "sum"),

            Expansion_Candidates=(
                "Expansion Candidate", "sum"
            )
        )

        .reset_index()
    )

    state_opportunity["Robust_Share"] = (

        state_opportunity["Robust_Districts"]

        / state_opportunity["Districts"]

    ) * 100

    state_metric_options = {

        "Average Opportunity Score": "Average_Score",

        "Robust Districts": "Robust_Districts",

        "Expansion Candidates": "Expansion_Candidates",

        "Robust District Share (%)": "Robust_Share"
    }

    state_opportunity_metric = st.selectbox(

        "Compare States By",

        list(state_metric_options.keys()),

        key="state_opportunity_metric"
    )

    state_metric_column = state_metric_options[
        state_opportunity_metric
    ]

    state_plot = (

        state_opportunity

        .nlargest(15, state_metric_column)

        .sort_values(state_metric_column)
    )

    fig_state_opportunity = px.bar(

        state_plot,

        x=state_metric_column,

        y="State",

        orientation="h",

        color_discrete_sequence=["#6739B7"],

        hover_data=[
            "Districts",
            "Average_Score",
            "Robust_Districts",
            "Expansion_Candidates"
        ],

        template="plotly_white",

        title=f"State Comparison | {state_opportunity_metric}"
    )

    fig_state_opportunity.update_layout(

        height=max(
            380,
            len(state_plot) * 38 + 100
        ),

        xaxis_title=state_opportunity_metric,

        yaxis_title="",

        margin=dict(
            l=30,
            r=40,
            t=70,
            b=50
        )
    )

    st.plotly_chart(

        fig_state_opportunity,

        width="stretch",

        key="state_opportunity_chart"
    )

    st.caption(

        "State averages are unweighted averages of the "
        "district scores matching the current filters."
    )

    st.divider()

    # ========================================================
    # ROBUST EXPANSION RECOMMENDATIONS
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'Robust Expansion Recommendations</div>',
        unsafe_allow_html=True
    )

    robust_filtered = filtered_opportunity[

        filtered_opportunity["Robust"]

    ].copy()

    if not robust_filtered.empty:

        robust_locations = ", ".join(

            robust_filtered["Location"]

            .head(5)

            .tolist()
        )

        r1, r2, r3 = st.columns(3)

        with r1:

            st.metric(

                "Robust Districts",

                len(robust_filtered)
            )

        with r2:

            st.metric(

                "States Represented",

                robust_filtered["State"].nunique()
            )

        with r3:

            st.metric(

                "Average Robust Score",

                f"{robust_filtered['Score'].mean():.2f}"
            )

        st.write("")

        st.markdown(

            f"""
            <div class="insight-box">

            <b>🎯 Recommended Expansion Shortlist</b>

            <br><br>

            <b>{len(robust_filtered)} districts</b>
            from
            <b>{robust_filtered['State'].nunique()} states</b>
            appear in the saved robust recommendations.

            <br><br>

            <b>Highest-ranked robust districts</b>

            <br>

            {robust_locations}

            <br><br>

            Evaluate these districts in the Expansion
            Simulator to compare budget allocation,
            onboarding capacity and expected activation.

            </div>
            """,

            unsafe_allow_html=True
        )

        st.write("")

        robust_display_columns = [

            col for col in [

                "National Rank",
                "State",
                "District",
                "Score",
                "Priority",
                "Users",
                "Merchants",
                "Merchant Gap",
                "Stable"

            ]

            if col in robust_filtered.columns
        ]

        st.dataframe(

            robust_filtered[
                robust_display_columns
            ].round(3),

            width="stretch",

            hide_index=True
        )

    else:

        st.info(

            "No matching robust district recommendations "
            "were found for the selected filters."
        )

    st.divider()

    # ========================================================
    # DOWNLOAD DISTRICT SHORTLIST
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'Expansion Shortlist & Reports</div>',
        unsafe_allow_html=True
    )

    export_columns = [

        col for col in [

            "Filtered Rank",
            "National Rank",
            "State",
            "District",
            "Score",
            "Priority",
            "Users",
            "Merchants",
            "Transactions",
            "Merchant Gap",
            "Coverage Gap",
            "User Growth",
            "Activity",
            "Robust",
            "Stable",
            "Expansion Candidate",
            "Watchlist",
            "Recommendation"

        ]

        if col in top_opportunity.columns
    ]

    opportunity_export = top_opportunity[
        export_columns
    ].copy()

    st.dataframe(

        opportunity_export.round(3),

        width="stretch",

        hide_index=True
    )

    download1, download2 = st.columns(2)

    with download1:

        st.download_button(

            label="Download Selected Districts",

            data=opportunity_export.to_csv(
                index=False
            ).encode("utf-8"),

            file_name="PulseIQ_District_Shortlist.csv",

            mime="text/csv",

            key="download_opportunity_shortlist"
        )

    with download2:

        st.download_button(

            label="Download Robust Recommendations",

            data=robust_filtered[
                export_columns
            ].to_csv(
                index=False
            ).encode("utf-8"),

            file_name="PulseIQ_Robust_Districts.csv",

            mime="text/csv",

            disabled=robust_filtered.empty,

            key="download_robust_recommendations"
        )

    # ========================================================
    # SCORING METHODOLOGY
    # ========================================================

    with st.expander(
        "How are opportunity scores calculated?"
    ):

        st.markdown("""

        ### Market Opportunity Score

        The opportunity score supports district-level
        merchant expansion prioritisation.

        The analysis uses four business dimensions.

        - Merchant coverage gaps
        - Registered user growth
        - Transaction activity
        - Market size

        ### Percentile Normalisation

        Features are transformed into percentile-based
        values to make differently scaled indicators
        comparable.

        ### Weighted Scoring

        Normalised indicators are combined using the
        scoring weights defined in the analysis notebook.

        The dashboard displays the previously calculated
        scores without recalculating them after filtering.

        ### Sensitivity Analysis

        Alternative scoring weights are evaluated to
        identify districts that remain attractive under
        different prioritisation assumptions.

        ### Historical Backtesting

        Historical recommendations are compared with
        subsequent observed outcomes and baseline strategies
        in the scoring notebook.

        ### Important Limitations

        - Opportunity scores are relative rankings.
        - Higher scores do not guarantee commercial returns.
        - Registered users may include inactive accounts.
        - Transaction activity includes multiple payment types.
        - Merchant coverage gaps are benchmark-based estimates.
        - Actual expansion requires local commercial validation.

        """)

    st.caption(

        "Source — PhonePe Pulse | "
        "District-level opportunity scoring and "
        "sensitivity analysis | PulseIQ"
    )

    st.divider()

# ============================================================
# MERCHANT EXPANSION SIMULATOR
# ============================================================

elif page == "Expansion Simulator":

    import re
    import json
    import math
    from pathlib import Path

    st.markdown(
        '<div class="dashboard-title">'
        'Merchant Expansion Simulator</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Simulate merchant acquisition budgets, workforce "
        "requirements and district-level expansion strategies."
    )

    st.divider()

    # ========================================================
    # LOAD SAVED SIMULATION DATA
    # ========================================================

    sim_base = Path(__file__).resolve().parent

    sim_folder = (
        sim_base / "Data" / "Results" / "Simulation"
    )

    sim_scoring = (
        sim_base / "Data" / "Results" / "Scoring"
    )

    sim_config_path = (
        sim_base / "Config" / "simulator_config.json"
    )

    @st.cache_data(show_spinner=False)
    def read_simulation_csv(path, modified_time):

        return pd.read_csv(path)

    def load_simulation_data(filename):

        path = sim_folder / filename

        if path.exists():

            return read_simulation_csv(
                str(path),
                path.stat().st_mtime_ns
            )

        return pd.DataFrame()

    saved_allocations = load_simulation_data(
        "combined_strategy_allocations.csv"
    )

    saved_budget = load_simulation_data(
        "district_budget_allocation.csv"
    )

    saved_strategy_summary = load_simulation_data(
        "strategy_objective_summary.csv"
    )

    saved_simulation_summary = load_simulation_data(
        "simulation_summary.csv"
    )

    saved_before_after = load_simulation_data(
        "before_after_summary.csv"
    )

    saved_workforce = load_simulation_data(
        "workforce_scenarios.csv"
    )

    saved_activation = load_simulation_data(
        "activation_scenarios.csv"
    )

    score_path = (
        sim_scoring / "district_opportunity_scores.csv"
    )

    if score_path.exists():

        sim_scores = read_simulation_csv(
            str(score_path),
            score_path.stat().st_mtime_ns
        )

    else:

        sim_scores = pd.DataFrame()

    sim_config = {}

    if sim_config_path.exists():

        with open(
            sim_config_path,
            "r",
            encoding="utf-8"
        ) as file:

            sim_config = json.load(file)

    # ========================================================
    # AUTOMATIC COLUMN DETECTION
    # ========================================================

    def sim_normalize(value):

        return re.sub(
            r"[^a-z0-9]",
            "",
            str(value).lower()
        )

    def sim_find_column(df, names):

        lookup = {

            sim_normalize(column): column

            for column in df.columns
        }

        for name in names:

            if sim_normalize(name) in lookup:

                return lookup[sim_normalize(name)]

        return None

    def sim_number(value):

        try:

            value = float(value)

            return value if np.isfinite(value) else None

        except (TypeError, ValueError):

            return None

    def sim_config_value(names, fallback):

        if not isinstance(sim_config, dict):

            return fallback

        for key, value in sim_config.items():

            if sim_normalize(key) in [
                sim_normalize(name) for name in names
            ]:

                result = sim_number(value)

                if result is not None and result > 0:

                    return result

        return fallback

    # ========================================================
    # DEFAULT SIMULATOR ASSUMPTIONS
    # ========================================================

    default_cost = sim_config_value(

        [
            "cost_per_merchant",
            "merchant_acquisition_cost",
            "acquisition_cost_per_merchant"
        ],

        500
    )

    default_activation = sim_config_value(

        [
            "activation_rate",
            "merchant_activation_rate"
        ],

        70
    )

    if default_activation <= 1:

        default_activation *= 100

    default_productivity = sim_config_value(

        [
            "merchants_per_agent_per_day",
            "daily_productivity"
        ],

        5
    )

    default_days = sim_config_value(

        [
            "working_days",
            "campaign_working_days"
        ],

        22
    )

    # ========================================================
    # SIMULATION INPUTS
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'Configure Expansion Scenario</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Adjust the assumptions to evaluate alternative "
        "merchant acquisition scenarios."
    )

    sim_input1, sim_input2 = st.columns(2)

    with sim_input1:

        budget_lakhs = st.number_input(

            "Expansion Budget (₹ Lakhs)",

            min_value=0.10,

            max_value=10000.0,

            value=50.0,

            step=5.0,

            key="simulation_budget"
        )

        acquisition_cost = st.number_input(

            "Acquisition Cost per Merchant (₹)",

            min_value=1.0,

            value=float(max(1, default_cost)),

            step=50.0,

            key="simulation_acquisition_cost"
        )

        activation_rate = st.slider(

            "Expected Merchant Activation Rate (%)",

            min_value=0,

            max_value=100,

            value=int(
                min(100, max(0, round(default_activation)))
            ),

            step=1,

            key="simulation_activation_rate"
        )

    with sim_input2:

        selected_strategy = st.selectbox(

            "Expansion Strategy",

            [
                "Balanced",
                "Growth First",
                "Coverage First"
            ],

            key="simulation_strategy"
        )

        sim_productivity = st.number_input(

            "Merchants Onboarded per Agent per Day",

            min_value=1,

            value=max(1, int(default_productivity)),

            step=1,

            key="simulation_productivity"
        )

        sim_days = st.number_input(

            "Working Days in Campaign",

            min_value=1,

            value=max(1, int(default_days)),

            step=1,

            key="simulation_days"
        )

    sim_input3, sim_input4 = st.columns(2)

    with sim_input3:

        sim_district_limit = st.selectbox(

            "Maximum Districts to Target",

            [5, 10, 20, 30, 50, "All"],

            index=2,

            key="simulation_district_limit"
        )

    with sim_input4:

        available_agents = st.number_input(

            "Available Field Agents (0 = No Limit)",

            min_value=0,

            value=0,

            step=5,

            key="simulation_agents"
        )

    sim_budget = budget_lakhs * 100000

    sim_activation = activation_rate / 100

    st.info(

        f"₹{sim_budget:,.0f} campaign budget | "
        f"₹{acquisition_cost:,.0f} per merchant | "
        f"{activation_rate}% expected activation | "
        f"{selected_strategy} strategy"
    )

    st.caption(

        "Scenario inputs are editable planning assumptions. "
        "Fallback defaults are ₹500 per merchant, 70% activation, "
        "5 onboardings per agent per day and 22 working days. "
        "These are illustrative until verified against the "
        "research assumptions."
    )

    # ========================================================
    # PREPARE DISTRICT DATA
    # ========================================================

    if saved_allocations.empty and sim_scores.empty:

        st.error(
            "No district allocation or scoring data found."
        )

        st.code(str(sim_folder))

        st.stop()

    # Detect saved strategy columns

    sim_strategy_col = sim_find_column(

        saved_allocations,

        [
            "Strategy",
            "Expansion_Strategy",
            "Strategy_Name",
            "Allocation_Strategy"
        ]
    )

    sim_weight_col = sim_find_column(

        saved_allocations,

        [
            "Allocated_Budget",
            "Budget_Allocated",
            "Allocated_Budget_INR",
            "Budget_Allocation",
            "Allocated_Merchants",
            "Merchants_Onboarded",
            "Planned_Merchants",
            "Allocation_Weight",
            "Allocation_Share"
        ]
    )

    # ========================================================
    # PREPARE OPPORTUNITY SCORES
    # ========================================================

    score_column_options = {

        "State": [
            "State", "State_Name"
        ],

        "District": [
            "District", "District_Name"
        ],

        "Score": [
            "Opportunity_Score",
            "Market_Opportunity_Score",
            "Final_Score",
            "Score"
        ],

        "Gap": [
            "National_Additional_Merchants",
            "Additional_Merchants",
            "Merchant_Gap"
        ],

        "Users": [
            "Registered_Users",
            "Total_Users",
            "Users"
        ],

        "Merchants": [
            "Registered_Merchants",
            "Total_Merchants",
            "Merchants"
        ],

        "Growth": [
            "User_YoY_Growth_Pct",
            "User_YoY_Growth",
            "User_Growth_YoY",
            "User_YoY",
            "User_Growth_Pct",
            "User_Growth"
        ]
    }

    sim_mapping = {

        label: sim_find_column(sim_scores, names)

        for label, names in score_column_options.items()
    }

    if sim_scores.empty:

        st.error(
            "The district opportunity scoring file is required."
        )

        st.stop()

    missing_sim_columns = [

        label for label, source in sim_mapping.items()

        if source is None
    ]

    if missing_sim_columns:

        with st.expander(
            "Configure simulation dataset columns",
            expanded=True
        ):

            for label in missing_sim_columns:

                sim_mapping[label] = st.selectbox(

                    f"Select source column for {label}",

                    options=list(sim_scores.columns),

                    index=None,

                    key=f"sim_mapping_{label}"
                )

    if any(
        sim_mapping[label] is None
        for label in ["State", "District", "Gap"]
    ):

        st.warning(

            "Select State, District and the estimated "
            "additional merchant count to continue."
        )

        st.stop()

    mapped_sources = [
        source for source in sim_mapping.values()
        if source is not None
    ]

    if len(mapped_sources) != len(set(mapped_sources)):

        st.error(
            "Each simulation metric requires a separate column."
        )

        st.stop()

    sim_master = pd.DataFrame({

        label: sim_scores[source]

        for label, source in sim_mapping.items()

        if source is not None
    })

    # Handle scoring periods

    sim_year_col = sim_find_column(
        sim_scores, ["Year"]
    )

    sim_quarter_col = sim_find_column(
        sim_scores, ["Quarter"]
    )

    sim_period_text = "Saved scoring snapshot"

    sim_has_multiple_periods = False

    if sim_year_col and sim_quarter_col:

        sim_master["Year"] = pd.to_numeric(

            sim_scores[sim_year_col],

            errors="coerce"
        )

        sim_master["Quarter"] = pd.to_numeric(

            sim_scores[sim_quarter_col],

            errors="coerce"
        )

        sim_periods = sim_master[
            ["Year", "Quarter"]
        ].dropna().drop_duplicates()

        sim_has_multiple_periods = len(sim_periods) > 1

        if sim_has_multiple_periods:

            sim_master = sim_master[

                (sim_master["Year"] == selected_year)

                &

                (sim_master["Quarter"] == selected_quarter)

            ].copy()

        if not sim_master.empty:

            period_row = sim_master[
                ["Year", "Quarter"]
            ].dropna()

            if not period_row.empty:

                sim_period_text = (

                    f"Q{int(period_row.iloc[0]['Quarter'])} "

                    f"{int(period_row.iloc[0]['Year'])}"
                )

    sim_master = sim_master.dropna(
        subset=["State", "District"]
    ).copy()

    for col in [
        "Gap", "Users", "Merchants", "Growth", "Score"
    ]:

        if col in sim_master.columns:

            sim_master[col] = pd.to_numeric(

                sim_master[col],

                errors="coerce"
            )

    sim_master["State"] = (
        sim_master["State"].astype(str).str.strip()
    )

    sim_master["District"] = (
        sim_master["District"].astype(str).str.strip()
    )

    sim_master = sim_master[

        sim_master["Gap"].notna()

        & np.isfinite(sim_master["Gap"])

        & (sim_master["Gap"] > 0)

    ].copy()

    sim_master["Gap"] = np.ceil(
        sim_master["Gap"]
    ).astype(int)

    if selected_state != "All India":

        sim_master = sim_master[

            sim_master["State"] == selected_state

        ].copy()

    if sim_master.empty:

        st.warning(

            "No eligible districts with positive merchant "
            "gaps are available for this selection."
        )

        st.stop()

    if sim_master.duplicated(
        ["State", "District"]
    ).any():

        st.error(
            "Duplicate district records detected. "
            "Check the scoring dataset and period."
        )

        st.stop()

    sim_master["Location"] = (

        sim_master["District"]

        + ", "

        + sim_master["State"]
    )

    sim_master["Join_Key"] = (

        sim_master["State"].str.lower()

        + "|"

        + sim_master["District"].str.lower()
    )

    st.caption(

        f"Planning geography — {selected_state} | "
        f"Scoring period — {sim_period_text}"
    )

    # ========================================================
    # READ SAVED STRATEGY ALLOCATION WEIGHTS
    # ========================================================

    saved_weight_maps = {}

    alloc_state = sim_find_column(
        saved_allocations,
        ["State", "State_Name"]
    )

    alloc_district = sim_find_column(
        saved_allocations,
        ["District", "District_Name"]
    )

    alloc_year = sim_find_column(
        saved_allocations, ["Year"]
    )

    alloc_quarter = sim_find_column(
        saved_allocations, ["Quarter"]
    )

    if all([

        sim_strategy_col,
        sim_weight_col,
        alloc_state,
        alloc_district

    ]):

        working_allocations = saved_allocations.copy()

        can_match_period = True

        if alloc_year and alloc_quarter:

            if (
                sim_year_col and sim_quarter_col
                and not sim_master.empty
            ):

                working_allocations = working_allocations[

                    (
                        pd.to_numeric(
                            working_allocations[alloc_year],
                            errors="coerce"
                        ) == sim_master["Year"].iloc[0]
                    )

                    &

                    (
                        pd.to_numeric(
                            working_allocations[alloc_quarter],
                            errors="coerce"
                        ) == sim_master["Quarter"].iloc[0]
                    )
                ].copy()

            else:

                can_match_period = False

        elif sim_has_multiple_periods:

            can_match_period = False

        working_allocations["Join_Key"] = (

            working_allocations[alloc_state]
            .astype(str).str.strip().str.lower()

            + "|"

            + working_allocations[alloc_district]
            .astype(str).str.strip().str.lower()
        )

        working_allocations["Saved_Weight"] = (

            pd.to_numeric(

                working_allocations[sim_weight_col],

                errors="coerce"

            ).fillna(0).clip(lower=0)
        )

        if can_match_period:

            for strategy_name in [

                "Growth First",
                "Coverage First",
                "Balanced"
            ]:

                allocation_subset = working_allocations[

                    working_allocations[sim_strategy_col]

                    .map(sim_normalize)

                    == sim_normalize(strategy_name)

                ].copy()

                if (

                    not allocation_subset.empty

                    and not allocation_subset.duplicated(
                        "Join_Key"
                    ).any()
                ):

                    saved_weight_maps[strategy_name] = (

                        allocation_subset

                        .set_index("Join_Key")[
                            "Saved_Weight"
                        ]
                    )

    # ========================================================
    # CALCULATE WORKFORCE CAPACITY
    # ========================================================

    affordable_merchants = int(

        sim_budget // acquisition_cost
    )

    capacity_per_agent = (

        sim_productivity * sim_days
    )

    if available_agents > 0:

        workforce_capacity = (

            available_agents * capacity_per_agent
        )

    else:

        workforce_capacity = affordable_merchants

    maximum_onboarding = min(

        affordable_merchants,

        workforce_capacity
    )

    # ========================================================
    # STRATEGY ALLOCATION ENGINE
    # ========================================================

    def allocate_merchants(weights, caps, total):

        weights = np.asarray(weights, dtype=float)

        caps = np.asarray(caps, dtype=int)

        allocated = np.zeros(len(caps), dtype=int)

        remaining = min(
            int(total), int(caps.sum())
        )

        while remaining > 0:

            available = caps - allocated

            active = available > 0

            if not active.any():

                break

            current_weights = np.where(
                active, weights, 0
            )

            if current_weights.sum() <= 0:

                current_weights = active.astype(float)

            quotas = (

                remaining

                * current_weights

                / current_weights.sum()
            )

            additions = np.minimum(

                np.floor(quotas).astype(int),

                available
            )

            allocated += additions

            remaining -= int(additions.sum())

            if remaining == 0:

                break

            available = caps - allocated

            fractions = quotas - np.floor(quotas)

            ranking = np.argsort(
                -fractions, kind="stable"
            )

            for idx in ranking:

                if remaining == 0:

                    break

                if (
                    available[idx] > 0
                    and current_weights[idx] > 0
                ):

                    allocated[idx] += 1

                    remaining -= 1

        return allocated

    # ========================================================
    # RUN ONE EXPANSION STRATEGY
    # ========================================================

    def run_expansion_strategy(strategy):

        data = sim_master.copy()

        data["Gap_Percentile"] = (
            data["Gap"].rank(pct=True)
        )

        if (
            "Growth" in data.columns
            and data["Growth"].notna().any()
        ):

            data["Growth_Percentile"] = (

                data["Growth"]

                .rank(pct=True)

                .fillna(0)
            )

        if (
            "Score" in data.columns
            and data["Score"].notna().any()
        ):

            data["Score_Percentile"] = (

                data["Score"]

                .rank(pct=True)

                .fillna(0)
            )

        source = "Live illustrative strategy"

        use_saved = False

        if strategy in saved_weight_maps:

            saved_weights = (

                data["Join_Key"]

                .map(saved_weight_maps[strategy])

                .fillna(0)
            )

            if saved_weights.sum() > 0:

                data["Weight"] = saved_weights

                data = data[
                    data["Weight"] > 0
                ].copy()

                source = "Saved allocation proportions"

                use_saved = True

        if not use_saved:

            if strategy == "Growth First":

                if "Growth_Percentile" not in data:

                    return None

                data = data[
                    data["Growth"].notna()
                ].copy()

                data["Weight"] = (
                    data["Growth_Percentile"]
                )

            elif strategy == "Coverage First":

                data["Weight"] = data["Gap"]

            else:

                if "Score_Percentile" in data:

                    data = data[
                        data["Score"].notna()
                    ].copy()

                    data["Weight"] = (
                        data["Score_Percentile"]
                    )

                elif "Growth_Percentile" in data:

                    data = data[
                        data["Growth"].notna()
                    ].copy()

                    data["Weight"] = (

                        0.5 * data["Growth_Percentile"]

                        + 0.5 * data["Gap_Percentile"]
                    )

                else:

                    return None

        if data.empty:

            return None

        data = data.sort_values(

            ["Weight", "State", "District"],

            ascending=[False, True, True]

        ).reset_index(drop=True)

        if sim_district_limit != "All":

            data = data.head(
                int(sim_district_limit)
            ).copy()

        data["Planned_Merchants"] = allocate_merchants(

            data["Weight"],

            data["Gap"],

            maximum_onboarding
        )

        data["Allocated_Budget"] = (

            data["Planned_Merchants"]

            * acquisition_cost
        )

        data["Expected_Active"] = (

            data["Planned_Merchants"]

            * sim_activation
        )

        data["Remaining_Gap"] = (

            data["Gap"]

            - data["Planned_Merchants"]
        ).clip(lower=0)

        data["Gap_Closure_Pct"] = (

            data["Planned_Merchants"]

            / data["Gap"]

        ) * 100

        data["Agent_Days"] = (

            data["Planned_Merchants"]

            / sim_productivity
        )

        data["Strategy"] = strategy

        data["Allocation_Source"] = source

        return data

    # ========================================================
    # RUN ALL THREE STRATEGIES
    # ========================================================

    strategy_outputs = {}

    for strategy_name in [

        "Growth First",
        "Coverage First",
        "Balanced"
    ]:

        result = run_expansion_strategy(strategy_name)

        if result is not None:

            strategy_outputs[strategy_name] = result

    if selected_strategy not in strategy_outputs:

        st.warning(

            "The selected strategy requires an additional "
            "growth or opportunity score column. Configure "
            "the missing column above or select Coverage First."
        )

        st.stop()

    simulation_result = strategy_outputs[
        selected_strategy
    ].copy()

    st.caption(

        "Allocation method — "

        + simulation_result[
            "Allocation_Source"
        ].iloc[0]
    )

    # ========================================================
    # CALCULATE SIMULATION RESULTS
    # ========================================================

    planned_merchants = int(

        simulation_result["Planned_Merchants"].sum()
    )

    expected_active = (

        simulation_result["Expected_Active"].sum()
    )

    allocated_budget = (

        simulation_result["Allocated_Budget"].sum()
    )

    unused_budget = max(

        0,

        sim_budget - allocated_budget
    )

    required_agents = math.ceil(

        planned_merchants / capacity_per_agent
    )

    targeted_districts = int(

        (
            simulation_result["Planned_Merchants"] > 0
        ).sum()
    )

    budget_utilisation = (

        allocated_budget / sim_budget

    ) * 100

    initial_total_gap = sim_master["Gap"].sum()

    remaining_total_gap = max(

        0,

        initial_total_gap - planned_merchants
    )

    total_gap_closure = (

        planned_merchants / initial_total_gap

    ) * 100

    cost_per_activation = (

        allocated_budget / expected_active

        if expected_active > 0

        else None
    )

    # ========================================================
    # SIMULATION KPI CARDS
    # ========================================================

    st.divider()

    st.markdown(
        '<div class="section-title">'
        'Projected Expansion Outcomes</div>',
        unsafe_allow_html=True
    )

    sk1, sk2, sk3, sk4 = st.columns(4)

    with sk1:

        st.metric(

            "Merchants Onboarded",

            f"{planned_merchants:,}"
        )

    with sk2:

        st.metric(

            "Expected Active Merchants",

            f"{expected_active:,.0f}",

            help=(
                "Expected active merchants based on "
                "the selected activation probability."
            )
        )

    with sk3:

        st.metric(

            "Field Agents Required",

            f"{required_agents:,}"
        )

    with sk4:

        st.metric(

            "Districts Targeted",

            targeted_districts
        )

    st.write("")

    sk5, sk6, sk7, sk8 = st.columns(4)

    with sk5:

        st.metric(

            "Budget Allocated",

            f"₹{allocated_budget / 100000:,.2f} L"
        )

    with sk6:

        st.metric(

            "Budget Utilisation",

            f"{budget_utilisation:.2f}%"
        )

    with sk7:

        st.metric(

            "Cost per Active Merchant",

            (
                f"₹{cost_per_activation:,.2f}"

                if cost_per_activation is not None

                else "N/A"
            )
        )

    with sk8:

        st.metric(

            "Estimated Gap Closure",

            f"{total_gap_closure:.2f}%"
        )

    st.write("")

    st.progress(

        float(
            min(1, max(0, budget_utilisation / 100))
        )
    )

    st.caption(

        f"Unused budget — ₹{unused_budget:,.0f}"
    )

    # ========================================================
    # DYNAMIC BUSINESS RECOMMENDATION
    # ========================================================

    if planned_merchants == 0:

        capacity_message = (

            "The selected scenario cannot onboard a "
            "merchant within the available budget and capacity."
        )

    elif (

        available_agents > 0

        and workforce_capacity < affordable_merchants

        and planned_merchants == workforce_capacity
    ):

        capacity_message = (

            "Workforce availability is limiting expansion. "
            "Consider increasing the number of agents "
            "or extending the campaign duration."
        )

    elif planned_merchants < maximum_onboarding:

        capacity_message = (

            "Eligible merchant gaps in the shortlisted "
            "districts limit further allocation. "
            "Consider expanding the district shortlist."
        )

    else:

        capacity_message = (

            "The acquisition budget is the primary "
            "constraint under the selected assumptions."
        )

    st.markdown(

        f"""
        <div class="insight-box">

        <b>🎯 Expansion Strategy Recommendation</b>

        <br><br>

        Under the <b>{selected_strategy}</b> strategy,
        a budget of <b>₹{sim_budget:,.0f}</b>
        could support onboarding
        <b>{planned_merchants:,} merchants</b>.

        <br><br>

        At an assumed activation rate of
        <b>{activation_rate}%</b>,
        approximately
        <b>{expected_active:,.0f} merchants</b>
        are expected to become active.

        <br><br>

        The campaign would require approximately
        <b>{required_agents:,} field agents</b>
        working for <b>{sim_days} days</b>.

        <br><br>

        <b>Operational Insight</b><br>

        {capacity_message}

        </div>
        """,

        unsafe_allow_html=True
    )

    st.divider()

    # ========================================================
    # DISTRICT-WISE BUDGET ALLOCATION
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'District-wise Budget Allocation</div>',
        unsafe_allow_html=True
    )

    sim_plot_metric = st.selectbox(

        "Select Allocation Metric",

        [
            "Allocated Budget",
            "Planned Merchants",
            "Expected Active Merchants",
            "Gap Closure (%)"
        ],

        key="simulation_plot_metric"
    )

    sim_plot_columns = {

        "Allocated Budget": "Allocated_Budget",

        "Planned Merchants": "Planned_Merchants",

        "Expected Active Merchants": "Expected_Active",

        "Gap Closure (%)": "Gap_Closure_Pct"
    }

    sim_plot_column = sim_plot_columns[
        sim_plot_metric
    ]

    sim_chart_data = (

        simulation_result[

            simulation_result["Planned_Merchants"] > 0

        ]

        .nlargest(20, sim_plot_column)

        .sort_values(sim_plot_column)
    )

    if not sim_chart_data.empty:

        fig_sim_allocation = px.bar(

            sim_chart_data,

            x=sim_plot_column,

            y="Location",

            orientation="h",

            color_discrete_sequence=["#6739B7"],

            hover_data=[

                "Allocated_Budget",
                "Planned_Merchants",
                "Expected_Active",
                "Gap_Closure_Pct"
            ],

            template="plotly_white",

            title=(
                f"Top Districts | {sim_plot_metric}"
            )
        )

        fig_sim_allocation.update_layout(

            height=max(

                430,

                len(sim_chart_data) * 36 + 120
            ),

            xaxis_title=sim_plot_metric,

            yaxis_title="",

            bargap=0.30,

            margin=dict(
                l=30,
                r=40,
                t=70,
                b=50
            )
        )

        fig_sim_allocation.update_yaxes(

            automargin=True
        )

        st.plotly_chart(

            fig_sim_allocation,

            width="stretch",

            key="simulator_district_allocation"
        )

    else:

        st.info(
            "No districts received budget in this scenario."
        )

    # ========================================================
    # STATE-WISE INVESTMENT DISTRIBUTION
    # ========================================================

    state_allocation = (

        simulation_result[

            simulation_result["Planned_Merchants"] > 0

        ]

        .groupby("State", as_index=False)

        .agg(

            Budget=("Allocated_Budget", "sum"),

            Merchants=("Planned_Merchants", "sum"),

            Active=("Expected_Active", "sum"),

            Districts=("District", "size")
        )

        .sort_values("Budget", ascending=False)
    )

    if not state_allocation.empty:

        st.markdown(
            '<div class="section-title">'
            'State-wise Investment Distribution</div>',
            unsafe_allow_html=True
        )

        sim_chart1, sim_chart2 = st.columns(2)

        with sim_chart1:

            fig_state_budget = px.pie(

                state_allocation,

                names="State",

                values="Budget",

                hole=0.60,

                title="Budget Distribution",

                color_discrete_sequence=[

                    "#6739B7",
                    "#14B8A6",
                    "#F59E0B",
                    "#3B82F6",
                    "#EC4899",
                    "#8B5CF6"
                ]
            )

            fig_state_budget.update_layout(

                height=440,

                margin=dict(
                    l=15,
                    r=15,
                    t=65,
                    b=30
                )
            )

            st.plotly_chart(

                fig_state_budget,

                width="stretch",

                key="simulator_state_budget"
            )

        with sim_chart2:

            fig_state_merchants = px.bar(

                state_allocation.head(10),

                x="State",

                y=["Merchants", "Active"],

                barmode="group",

                title="Onboarded vs Expected Active",

                color_discrete_sequence=[
                    "#6739B7",
                    "#14B8A6"
                ],

                template="plotly_white"
            )

            fig_state_merchants.update_layout(

                height=440,

                yaxis_title="Merchants",

                xaxis_title="",

                legend_title_text="",

                legend=dict(
                    orientation="h"
                )
            )

            fig_state_merchants.update_xaxes(
                tickangle=-40
            )

            st.plotly_chart(

                fig_state_merchants,

                width="stretch",

                key="simulator_state_merchants"
            )

    st.divider()

    # ========================================================
    # BEFORE VS AFTER EXPANSION
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'Before vs After Expansion</div>',
        unsafe_allow_html=True
    )

    before_after_data = pd.DataFrame({

        "Scenario": [

            "Before Expansion",

            "After Expansion"
        ],

        "Merchant Gap": [

            initial_total_gap,

            remaining_total_gap
        ]
    })

    ba1, ba2 = st.columns(2)

    with ba1:

        fig_before_after = px.bar(

            before_after_data,

            x="Scenario",

            y="Merchant Gap",

            color="Scenario",

            text="Merchant Gap",

            color_discrete_map={

                "Before Expansion": "#EF4444",

                "After Expansion": "#14B8A6"
            },

            template="plotly_white",

            title="Estimated Merchant Coverage Gap"
        )

        fig_before_after.update_traces(

            texttemplate="%{text:,.0f}",

            textposition="outside",

            cliponaxis=False
        )

        fig_before_after.update_layout(

            height=420,

            showlegend=False,

            xaxis_title="",

            yaxis_title="Additional Merchants Required",

            yaxis_range=[
                0, initial_total_gap * 1.20
            ]
        )

        st.plotly_chart(

            fig_before_after,

            width="stretch",

            key="simulator_before_after"
        )

    with ba2:

        fig_gap_gauge = go.Figure(

            go.Indicator(

                mode="gauge+number",

                value=total_gap_closure,

                number=dict(

                    suffix="%",

                    valueformat=".2f"
                ),

                title=dict(

                    text="Projected Gap Closure"
                ),

                gauge=dict(

                    axis=dict(
                        range=[0, 100]
                    ),

                    bar=dict(
                        color="#6739B7"
                    ),

                    bgcolor="white",

                    borderwidth=0,

                    steps=[

                        {
                            "range": [0, 100],
                            "color": "#EEE8F8"
                        }
                    ]
                )
            )
        )

        fig_gap_gauge.update_layout(

            height=420,

            margin=dict(
                l=35,
                r=35,
                t=80,
                b=40
            )
        )

        st.plotly_chart(

            fig_gap_gauge,

            width="stretch",

            key="simulator_gap_gauge"
        )

    st.caption(

        "Gap closure compares projected new registrations "
        "with the original merchant gap across eligible "
        "districts in the selected geography. "
        "It assumes the benchmark remains unchanged."
    )

    # ========================================================
    # WORKFORCE AND ACTIVATION ANALYSIS
    # ========================================================

    st.divider()

    st.markdown(
        '<div class="section-title">'
        'Workforce & Activation Planning</div>',
        unsafe_allow_html=True
    )

    wf1, wf2, wf3 = st.columns(3)

    with wf1:

        st.metric(

            "Total Agent-Days",

            f"{planned_merchants / sim_productivity:,.1f}"
        )

    with wf2:

        st.metric(

            "Capacity per Agent",

            f"{capacity_per_agent:,}"
        )

    with wf3:

        st.metric(

            "Expected Inactive Merchants",

            f"{planned_merchants - expected_active:,.0f}"
        )

    activation_values = sorted(

        set(

            list(range(30, 101, 10))

            + [activation_rate]
        )
    )

    activation_analysis = pd.DataFrame({

        "Activation Rate": activation_values
    })

    activation_analysis["Expected Active Merchants"] = (

        planned_merchants

        * activation_analysis["Activation Rate"]

        / 100
    )

    activation_analysis["Cost Per Active Merchant"] = (

        allocated_budget

        / activation_analysis[
            "Expected Active Merchants"
        ].replace(0, np.nan)
    )

    fig_activation = px.line(

        activation_analysis,

        x="Activation Rate",

        y="Expected Active Merchants",

        markers=True,

        template="plotly_white",

        title="Activation Rate Sensitivity Analysis",

        color_discrete_sequence=["#6739B7"]
    )

    fig_activation.update_traces(

        line=dict(width=3),

        marker=dict(size=9)
    )

    fig_activation.add_vline(

        x=activation_rate,

        line_dash="dash",

        line_color="#14B8A6",

        annotation_text="Selected Rate"
    )

    fig_activation.update_xaxes(

        ticksuffix="%",

        title="Merchant Activation Rate"
    )

    fig_activation.update_layout(

        height=420,

        hovermode="x unified"
    )

    st.plotly_chart(

        fig_activation,

        width="stretch",

        key="simulator_activation_sensitivity"
    )

    st.divider()

    # ========================================================
    # EXPANSION STRATEGY COMPARISON
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        'Expansion Strategy Comparison</div>',
        unsafe_allow_html=True
    )

    comparison_records = []

    for name, result in strategy_outputs.items():

        result_merchants = int(

            result["Planned_Merchants"].sum()
        )

        result_budget = result[
            "Allocated_Budget"
        ].sum()

        result_active = result[
            "Expected_Active"
        ].sum()

        invested = result[
            result["Planned_Merchants"] > 0
        ]

        comparison_row = {

            "Strategy": name,

            "Budget Allocated": result_budget,

            "Merchants": result_merchants,

            "Expected Active": result_active,

            "Districts": len(invested),

            "States": invested["State"].nunique(),

            "Gap Closure (%)": (

                result_merchants

                / initial_total_gap

            ) * 100,

            "Allocation Method":
                result["Allocation_Source"].iloc[0]
        }

        for source_col, target_col in [

            ("Score", "Weighted Opportunity Score"),

            ("Growth", "Weighted User Growth")
        ]:

            if source_col in invested.columns:

                valid_invested = invested.dropna(
                    subset=[source_col]
                )

                if not valid_invested.empty:

                    comparison_row[target_col] = np.average(

                        valid_invested[source_col],

                        weights=valid_invested[
                            "Planned_Merchants"
                        ]
                    )

        comparison_records.append(comparison_row)

    strategy_comparison = pd.DataFrame(
        comparison_records
    )

    comparison_options = [

        col for col in [

            "Merchants",
            "Expected Active",
            "Districts",
            "States",
            "Gap Closure (%)",
            "Weighted Opportunity Score",
            "Weighted User Growth"

        ]

        if col in strategy_comparison.columns
    ]

    selected_comparison = st.selectbox(

        "Compare Strategies By",

        comparison_options,

        key="simulation_comparison_metric"
    )

    fig_strategy = px.bar(

        strategy_comparison,

        x="Strategy",

        y=selected_comparison,

        color="Strategy",

        text=selected_comparison,

        color_discrete_map={

            "Growth First": "#3B82F6",

            "Coverage First": "#14B8A6",

            "Balanced": "#6739B7"
        },

        template="plotly_white",

        title=f"Strategy Comparison | {selected_comparison}"
    )

    fig_strategy.update_traces(

        texttemplate="%{text:,.2f}",

        textposition="outside",

        cliponaxis=False
    )

    fig_strategy.update_layout(

        height=450,

        showlegend=False,

        xaxis_title="",

        bargap=0.45,

        margin=dict(
            l=30,
            r=30,
            t=85,
            b=50
        )
    )

    st.plotly_chart(

        fig_strategy,

        width="stretch",

        key="simulator_strategy_comparison"
    )

    st.dataframe(

        strategy_comparison.round(2),

        width="stretch",

        hide_index=True
    )

    st.caption(

        "With identical acquisition costs and activation "
        "rates, strategies may produce the same number of "
        "merchants. Their geographical allocation and "
        "target market characteristics can still differ."
    )

    # ========================================================
    # DOWNLOADABLE EXPANSION REPORT
    # ========================================================

    st.divider()

    st.markdown(
        '<div class="section-title">'
        'District Expansion Plan</div>',
        unsafe_allow_html=True
    )

    simulation_export = simulation_result[
        [
            "State",
            "District",
            "Strategy",
            "Gap",
            "Planned_Merchants",
            "Expected_Active",
            "Allocated_Budget",
            "Remaining_Gap",
            "Gap_Closure_Pct",
            "Agent_Days",
            "Allocation_Source"
        ]
    ].copy()

    simulation_export = simulation_export.sort_values(

        "Allocated_Budget",

        ascending=False
    )

    simulation_export["Cost_Per_Merchant"] = (
        acquisition_cost
    )

    simulation_export["Activation_Rate_Pct"] = (
        activation_rate
    )

    simulation_export["Working_Days"] = sim_days

    simulation_export["Daily_Productivity"] = (
        sim_productivity
    )

    simulation_export["Scoring_Period"] = (
        sim_period_text
    )

    st.dataframe(

        simulation_export.round(2),

        width="stretch",

        hide_index=True
    )

    report1, report2 = st.columns(2)

    with report1:

        st.download_button(

            label="Download District Expansion Plan",

            data=simulation_export.to_csv(
                index=False
            ).encode("utf-8"),

            file_name=(
                f"PulseIQ_"
                f"{selected_strategy.replace(' ', '_')}"
                f"_Expansion_Plan.csv"
            ),

            mime="text/csv",

            key="download_simulation_plan"
        )

    with report2:

        st.download_button(

            label="Download Strategy Comparison",

            data=strategy_comparison.to_csv(
                index=False
            ).encode("utf-8"),

            file_name="PulseIQ_Strategy_Comparison.csv",

            mime="text/csv",

            key="download_simulation_comparison"
        )

    # ========================================================
    # SAVED DAY 3 SIMULATION RESULTS
    # ========================================================

    with st.expander(
        "View Original Day 3 Simulation Results"
    ):

        st.caption(

            "These are the original notebook outputs. "
            "They remain unchanged when live inputs change."
        )

        original_reports = {

            "Simulation Summary":
                saved_simulation_summary,

            "Strategy Objectives":
                saved_strategy_summary,

            "Before vs After":
                saved_before_after,

            "Workforce Scenarios":
                saved_workforce,

            "Activation Scenarios":
                saved_activation
        }

        for report_name, report_data in (
            original_reports.items()
        ):

            if not report_data.empty:

                st.markdown(f"#### {report_name}")

                st.dataframe(

                    report_data,

                    width="stretch",

                    hide_index=True
                )

    # ========================================================
    # SIMULATION METHODOLOGY
    # ========================================================

    with st.expander(
        "Simulation Methodology & Assumptions"
    ):

        st.markdown("""

        ### 1. Acquisition Capacity

        ```
        Affordable Merchants =
        Floor(Total Budget / Acquisition Cost)
        ```

        ### 2. Expected Merchant Activation

        ```
        Expected Active Merchants =
        Planned Merchants × Activation Rate
        ```

        ### 3. Workforce Requirements

        ```
        Field Agents Required =
        Ceiling(
            Planned Merchants /
            (Daily Productivity × Working Days)
        )
        ```

        ### 4. Coverage Improvement

        ```
        Gap Closure (%) =
        Planned Merchants / Initial Merchant Gap × 100
        ```

        ### 5. Cost Efficiency

        ```
        Cost per Active Merchant =
        Allocated Budget / Expected Active Merchants
        ```

        ### 6. Allocation Strategies

        Saved allocation proportions are reused when
        matching data is available.

        Otherwise, the live scenario uses these
        illustrative allocation rules.

        - Growth First prioritises user growth percentiles.
        - Coverage First prioritises absolute merchant gaps.
        - Balanced prioritises opportunity score percentiles.
        - If opportunity scores are unavailable, Balanced
          uses equal growth and coverage percentile weights.

        Allocation is restricted by district merchant gaps,
        budget and available workforce capacity.

        ### 7. Limitations

        - Acquisition costs are assumed to include all
          applicable onboarding expenses.
        - Costs are constant across districts.
        - Workforce productivity is assumed to be uniform.
        - Field agents can be shared across districts.
        - Activation rates represent expected outcomes.
        - Merchant registrations are not guaranteed activity.
        - Travel, churn and geographical constraints are
          not separately modelled.
        - Revenue and profit are not forecast.
        - Results are hypothetical planning scenarios.

        """)

    st.caption(

        "PulseIQ | Independent merchant expansion "
        "scenario analysis using PhonePe Pulse data."
    )

    st.divider()    
else:

    st.markdown(
        f'<div class="dashboard-title">{page}</div>',
        unsafe_allow_html=True
    )

    st.info("This section is under development.")


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "PulseIQ | Independent analytics project using public "
    "PhonePe Pulse data. Not affiliated with PhonePe."
)