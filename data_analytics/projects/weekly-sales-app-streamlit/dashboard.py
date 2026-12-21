
import streamlit as st
import pandas as pd
import plotly.express as px
import statistics

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------
st.set_page_config(
    page_title="Weekly Sales Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------
# CUSTOM CSS AND FONTS
# ----------------------------------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: #f4f6fb;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827, #312e81);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.main-title {
    font-size: 32px;
    font-weight: 800;
    color: #312e81;
    margin-bottom: 5px;
}

.subtitle {
    color: #64748b;
    font-size: 14px;
    margin-bottom: 25px;
}

.metric-card {
    background: white;
    padding: 22px;
    border-radius: 16px;
    border-left: 5px solid #6366f1;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.06);
    min-height: 120px;
}

.metric-label {
    color: #64748b;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #1e293b;
    font-size: 25px;
    font-weight: 800;
    margin-top: 10px;
}

.section-title {
    color: #312e81;
    font-size: 22px;
    font-weight: 700;
    margin-top: 20px;
}

.info-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0px 3px 12px rgba(0,0,0,0.05);
    margin-bottom: 12px;
}

.footer {
    text-align: center;
    color: #64748b;
    padding: 25px;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)


# ----------------------------------
# EXCEL DATA IMPORT
# ----------------------------------
df = pd.read_excel(
    "Weekly_Sales_Summary.xlsx",
    sheet_name="SalesData"
)

df1 = pd.DataFrame(df)

# Clean and validate data
df1["Sales"] = pd.to_numeric(df1["Sales"], errors="coerce")
df1 = df1.dropna(subset=["Day", "Sales"])

sales = df1["Sales"]

total_sales = sales.sum()
max_sales = sales.max()
min_sales = sales.min()
mean_sales = sales.mean()
median_sales = statistics.median(sales)
mode_sales = statistics.mode(sales)

std_sales = (
    statistics.stdev(sales)
    if len(sales) > 1 else 0
)


# ----------------------------------
# SIDEBAR
# ----------------------------------
st.sidebar.markdown("""
<h2 style='text-align:center;'>
📊 SALES PANEL
</h2>
<p style='text-align:center;font-size:12px;'>
Weekly Business Analytics
</p>
<hr>
""", unsafe_allow_html=True)

st.sidebar.image(
    "https://cdn-icons-png.flaticon.com/512/3135/3135715.png",
    width=90
)

st.sidebar.markdown("### 👨‍💻 Dashboard Menu")

menu = st.sidebar.radio(
    "Select Dashboard",
    [
        "🏠 Overview",
        "📈 Sales Analysis",
        "📋 Sales Records",
        "🧮 Statistics"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "📁 Data Source: Weekly_Sales_Summary.xlsx"
)

st.sidebar.success("🟢 Excel Connected")


# ----------------------------------
# DASHBOARD HEADER
# ----------------------------------
st.markdown(
    '<div class="main-title">📊 Weekly Sales Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Business Intelligence | '
    'Weekly Revenue & Statistical Analysis</div>',
    unsafe_allow_html=True
)


# ----------------------------------
# OVERVIEW PAGE
# ----------------------------------
if menu == "🏠 Overview":

    st.success("✔ Weekly Sales Report Generated Successfully!")

    st.markdown("### 💰 Business Performance Overview")

    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        (col1, "💰 Total Revenue", f"₹{total_sales:,.2f}"),
        (col2, "📈 Maximum Sales", f"₹{max_sales:,.2f}"),
        (col3, "📉 Minimum Sales", f"₹{min_sales:,.2f}"),
        (col4, "📊 Average Sales", f"₹{mean_sales:,.2f}")
    ]

    for column, label, value in metrics:
        with column:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("### 📊 Weekly Sales Distribution")

    pie_fig = px.pie(
        df1,
        names="Day",
        values="Sales",
        hole=0.45,
        title="Day Wise Weekly Sales Report",
        color_discrete_sequence=px.colors.qualitative.Set2
    )

    pie_fig.update_traces(
        textposition="inside",
        textinfo="label+percent",
        hovertemplate="<b>%{label}</b><br>Sales: ₹%{value:,.2f}<br>Share: %{percent}<extra></extra>"
    )

    pie_fig.update_layout(
        font_family="Poppins",
        title_font_size=20,
        paper_bgcolor="white",
        plot_bgcolor="white",
        height=450
    )

    st.plotly_chart(pie_fig, use_container_width=True)


# ----------------------------------
# SALES ANALYSIS PAGE
# ----------------------------------
elif menu == "📈 Sales Analysis":

    st.markdown("### 📈 Weekly Revenue Analysis")

    col1, col2 = st.columns(2)

    with col1:
        bar_fig = px.bar(
            df1,
            x="Day",
            y="Sales",
            title="Daily Sales Comparison",
            text_auto=".2s",
            color="Sales",
            color_continuous_scale="Viridis"
        )

        bar_fig.update_layout(
            font_family="Poppins",
            paper_bgcolor="white",
            plot_bgcolor="white"
        )

        st.plotly_chart(bar_fig, use_container_width=True)

    with col2:
        line_fig = px.line(
            df1,
            x="Day",
            y="Sales",
            title="Weekly Sales Trend",
            markers=True
        )

        line_fig.update_traces(
            line=dict(width=4),
            marker=dict(size=10)
        )

        line_fig.update_layout(
            font_family="Poppins",
            paper_bgcolor="white",
            plot_bgcolor="white"
        )

        st.plotly_chart(line_fig, use_container_width=True)


# ----------------------------------
# SALES RECORDS PAGE
# ----------------------------------
elif menu == "📋 Sales Records":

    st.markdown("### 📋 Excel Sales Records")

    st.write("Complete weekly sales dataset imported from Excel.")

    st.dataframe(
        df1,
        use_container_width=True,
        hide_index=True
    )

    csv_data = df1.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇ Download Sales Report CSV",
        data=csv_data,
        file_name="weekly_sales_report.csv",
        mime="text/csv"
    )


# ----------------------------------
# STATISTICS PAGE
# ----------------------------------
elif menu == "🧮 Statistics":

    st.markdown("### 🧮 Statistical Calculations")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"""
        <div class="info-card">
            <h4>📊 Central Tendency</h4>
            <p>Mean: ₹{mean_sales:,.2f}</p>
            <p>Median: ₹{median_sales:,.2f}</p>
            <p>Mode: ₹{mode_sales:,.2f}</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="info-card">
            <h4>📈 Data Distribution</h4>
            <p>Maximum: ₹{max_sales:,.2f}</p>
            <p>Minimum: ₹{min_sales:,.2f}</p>
            <p>Standard Deviation: ₹{std_sales:,.2f}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 📐 Statistical Summary")

    st.dataframe(
        df1["Sales"].describe().to_frame("Sales Summary"),
        use_container_width=True
    )


# ----------------------------------
# FOOTER
# ----------------------------------
st.markdown("""
<div class="footer">
    © 2026 Weekly Sales Analytics Dashboard |
    Developed using Python, Pandas, Streamlit & Plotly 🚀
</div>
""", unsafe_allow_html=True)
