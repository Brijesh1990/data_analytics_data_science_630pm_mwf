
import streamlit as st
import pandas as pd
import openpyxl
import plotly.express as px
import statistics

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------
st.set_page_config(
    page_title="Weekly Sales Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------
# CUSTOM CSS
# ---------------------------------
st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #f4f7fb, #e9eff8);
    color: #172554;
}

/* Main content */
.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

/* Header */
.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #172554;
    margin-bottom: 5px;
}

.subtitle {
    font-size: 15px;
    color: #64748b;
    margin-bottom: 25px;
}

/* KPI Cards */
div[data-testid="stMetric"] {
    background: white;
    padding: 22px 18px;
    border-radius: 16px;
    border: 1px solid #e2e8f0;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.07);
    min-height: 125px;
}

div[data-testid="stMetricLabel"] {
    color: #64748b;
    font-size: 14px;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #1d4ed8;
    font-size: 27px;
    font-weight: 800;
}

/* Section headers */
h2, h3 {
    color: #172554 !important;
    font-weight: 750 !important;
}

/* Information cards */
.info-card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    border-left: 5px solid #2563eb;
    box-shadow: 0 4px 15px rgba(0,0,0,0.05);
    margin-bottom: 15px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #172554;
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

/* Dataframe */
div[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
}

/* Buttons */
.stDownloadButton button {
    background: #2563eb;
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: 600;
}

/* Alert */
div[data-testid="stAlert"] {
    border-radius: 12px;
}
.main-title
{
margin-top:6%;    
}

/* Responsive */
@media (max-width: 768px) {
    .main-title {
        font-size: 25px;
    }

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    div[data-testid="stMetric"] {
        padding: 14px;
        min-height: 110px;
    }

    div[data-testid="stMetricValue"] {
        font-size: 21px;
    }
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# LOAD EXCEL DATA
# ---------------------------------
@st.cache_data
def load_data():
    data = pd.read_excel(
        "Weekly_Sales_Summary.xlsx",
        sheet_name="SalesData"
    )

    data["Sales"] = pd.to_numeric(
        data["Sales"], errors="coerce"
    )

    data = data.dropna(subset=["Sales"])

    return data


try:
    df = load_data()

except Exception as e:
    st.error(f"Unable to load Excel file: {e}")
    st.info(
        "Please keep Weekly_Sales_Summary.xlsx "
        "in the same folder as app.py."
    )
    st.stop()


if df.empty:
    st.warning("No valid sales records found.")
    st.stop()


# ---------------------------------
# SIDEBAR
# ---------------------------------
st.sidebar.title("📊 SALES ANALYTICS")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Sales Analysis",
        "Mathematical Report",
        "Data Records"
    ]
)

st.sidebar.markdown("---")
st.sidebar.success("Excel Data Connected")

st.sidebar.caption(
    f"Total Records: {len(df)}"
)


# ---------------------------------
# CALCULATIONS
# ---------------------------------
total_sales = df["Sales"].sum()
max_sales = df["Sales"].max()
min_sales = df["Sales"].min()
avg_sales = df["Sales"].mean()
median_sales = statistics.median(df["Sales"])

mode_sales = statistics.mode(df["Sales"])

std_sales = (
    statistics.stdev(df["Sales"])
    if len(df) > 1 else 0
)

total_products = (
    df["Product"].nunique()
    if "Product" in df.columns else 0
)


# ---------------------------------
# HEADER
# ---------------------------------
st.markdown(
    '<div class="main-title">📊 Weekly Sales Analytics</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Professional Business Intelligence & Sales Reporting Dashboard'
    '</div>',
    unsafe_allow_html=True
)

st.success("✔ Excel Dataset Successfully Loaded")


# ---------------------------------
# DASHBOARD PAGE
# ---------------------------------
if page == "Dashboard":

    st.header("📈 Business Overview")

    # KPI CARDS
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Revenue",
            f"₹ {total_sales:,.2f}"
        )

    with col2:
        st.metric(
            "Maximum Sales",
            f"₹ {max_sales:,.2f}"
        )

    with col3:
        st.metric(
            "Average Sales",
            f"₹ {avg_sales:,.2f}"
        )

    with col4:
        st.metric(
            "Total Products",
            f"{total_products:,}"
        )

    st.markdown("---")

    # SECOND ROW
    st.subheader("💰 Revenue Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Minimum Sales",
            f"₹ {min_sales:,.2f}"
        )

    with col2:
        st.metric(
            "Median Sales",
            f"₹ {median_sales:,.2f}"
        )

    with col3:
        st.metric(
            "Standard Deviation",
            f"₹ {std_sales:,.2f}"
        )

    st.markdown("---")

    # CHARTS
    st.subheader("📊 Sales Visualization")

    col1, col2 = st.columns(2)

    with col1:

        if "Day" in df.columns:

            pie_fig = px.pie(
                df,
                names="Day",
                values="Sales",
                hole=0.45,
                title="Day-wise Revenue Distribution",
                color_discrete_sequence=px.colors.qualitative.Set2
            )

            pie_fig.update_layout(
                template="plotly_white",
                paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#172554"),
                legend_title="Days"
            )

            st.plotly_chart(
                pie_fig,
                use_container_width=True
            )

    with col2:

        if "Day" in df.columns:

            bar_fig = px.bar(
                df,
                x="Day",
                y="Sales",
                title="Weekly Sales Performance",
                text_auto=".2s",
                color="Sales",
                color_continuous_scale="Blues"
            )

            bar_fig.update_layout(
                template="plotly_white",
                paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#172554"),
                xaxis_title="Days",
                yaxis_title="Sales (₹)"
            )

            st.plotly_chart(
                bar_fig,
                use_container_width=True
            )

    st.markdown("---")

    st.subheader("📋 Recent Sales Records")

    st.dataframe(
        df.head(10),
        use_container_width=True,
        hide_index=True
    )


# ---------------------------------
# SALES ANALYSIS
# ---------------------------------
elif page == "Sales Analysis":

    st.header("📊 Detailed Sales Analysis")

    if "Day" in df.columns:

        selected_day = st.selectbox(
            "Select Sales Day",
            ["All Days"] + df["Day"].dropna().unique().tolist()
        )

        if selected_day == "All Days":
            filtered_df = df.copy()
        else:
            filtered_df = df[df["Day"] == selected_day]

        st.metric(
            "Selected Sales Revenue",
            f"₹ {filtered_df['Sales'].sum():,.2f}"
        )

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

        if not filtered_df.empty:

            fig = px.bar(
                filtered_df,
                x="Day",
                y="Sales",
                color="Sales",
                title="Filtered Sales Analysis",
                text_auto=True,
                color_continuous_scale="Viridis"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )


# ---------------------------------
# MATHEMATICAL REPORT
# ---------------------------------
elif page == "Mathematical Report":

    st.header("🧮 Statistical & Mathematical Report")

    st.info(
        "All mathematical calculations are performed "
        "using Pandas and Python Statistics."
    )

    report = {
        "Calculation": [
            "Total Sales",
            "Maximum Sales",
            "Minimum Sales",
            "Mean",
            "Median",
            "Mode",
            "Standard Deviation",
            "Variance",
            "Count"
        ],

        "Result": [
            total_sales,
            max_sales,
            min_sales,
            avg_sales,
            median_sales,
            mode_sales,
            std_sales,
            statistics.variance(df["Sales"]) if len(df) > 1 else 0,
            len(df)
        ]
    }

    report_df = pd.DataFrame(report)

    st.dataframe(
        report_df,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("📐 Statistical Explanation")

    st.write(f"**1. Total Sales:** ₹ {total_sales:,.2f}")
    st.write(f"**2. Maximum Sales:** ₹ {max_sales:,.2f}")
    st.write(f"**3. Minimum Sales:** ₹ {min_sales:,.2f}")
    st.write(f"**4. Mean:** ₹ {avg_sales:,.2f}")
    st.write(f"**5. Median:** ₹ {median_sales:,.2f}")
    st.write(f"**6. Mode:** ₹ {mode_sales:,.2f}")
    st.write(f"**7. Standard Deviation:** {std_sales:,.2f}")


# ---------------------------------
# DATA RECORDS
# ---------------------------------
elif page == "Data Records":

    st.header("📑 Complete Excel Dataset")

    search = st.text_input(
        "🔍 Search in dataset"
    )

    display_df = df.copy()

    if search:
        mask = display_df.astype(str).apply(
            lambda col: col.str.contains(
                search,
                case=False,
                na=False
            )
        ).any(axis=1)

        display_df = display_df[mask]

    st.write(
        f"Total Records Found: {len(display_df)}"
    )

    st.dataframe(
        display_df,
        use_container_width=True,
        height=450,
        hide_index=True
    )

    # DOWNLOAD EXCEL
    excel_data = display_df.to_excel(
        index=False,
        engine="openpyxl"
    )

    st.download_button(
        "⬇ Download Excel Report",
        data=excel_data,
        file_name="Weekly_Sales_Report.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )


# ---------------------------------
# FOOTER
# ---------------------------------
st.markdown("---")

st.markdown(
    """
    <div style="
        text-align:center;
        color:#64748b;
        padding:15px;
        font-size:13px;
    ">
        © 2026 Weekly Sales Analytics Dashboard
        <br>
        Developed with ❤️ using Python, Streamlit, Pandas & Plotly
    </div>
    """,
    unsafe_allow_html=True
)
