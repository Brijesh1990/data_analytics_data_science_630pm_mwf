import streamlit as st 
import pandas as pd 
import openpyxl
import plotly.express as px
import statistics
df=pd.read_excel("Weekly_Sales_Summary.xlsx", sheet_name="SalesData")
# calculate total sales 
total_sales=df["Sales"].sum()
# calculate dataframes 
df1=pd.DataFrame(df)
st.title("Weekly sales Report App 📃🚀📃")
st.write("100% best accurate Result")
st.success("✔ Report Generated In Dashboard Successfully!!!")
# create a KPI Card 
col1, col2, col3, col4=st.columns(4)
with col1:
    st.metric(
        label="Total Sales ₹",
        value=f"{total_sales}"
    )
with col2:
    st.metric(
        label="Max Sales ₹",
        value=f"{df["Sales"].max()}"
    )
with col3:
    st.metric(
        label="Average Sales ₹",
        value=f"{df["Sales"].mean()}"
    )
with col4:
    st.metric(
        label="Total Products",
        value=f"{df["Product"].count()}"
    )

st.header("Weekly sales App 👉🏿")
st.metric(
    label="₹ Total Weekly Revenue",
    value=f"Totals sales ₹:{total_sales}",
    delta="15%"
    
)
# pass a warning messages 
st.warning("⚠ All Mathematical Calculations come from Excel Data set using Pandas")

#calculate all mathematicals expression
st.divider()
st.header("All Mathematical calculations")
st.write(f"Total Weekly Revenue :{df["Sales"].sum()}")
st.write(f"Total Weekly Max Sales :{df["Sales"].max()}")
st.write(f"Total Weekly Min Sales :{df["Sales"].min()}")
st.write(f"Total Weekly Mean Sales :{df["Sales"].mean()}")
st.write(f"Total Weekly Mode Sales :{statistics.mode(df["Sales"])}")
st.write(f"Total Weekly Midean Sales :{statistics.median(df["Sales"])}")

st.write(f"Total Weekly standard derivation :{statistics.stdev(df["Sales"])}")

# tabular layout
st.divider()
st.header("Totals sales Report in Tabular Layout 📃")
st.write("Display all excels dataset")
st.table(df)

# total weekly sales  analysis in chart
pie_fig=px.pie(
    df1,
    names="Day",
    values="Sales", 
    hole=0.3, 
    title="Weekly wise Sales Report"
        
)
# Display chart in Streamlit dashboard
st.plotly_chart(pie_fig, use_container_width=True)