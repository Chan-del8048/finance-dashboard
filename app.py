import streamlit as st
import pandas as pd

st.title("Company Finance Dashboard")

data = pd.DataFrame({
    "Month": ["January", "February", "March", "April"],
    "Revenue": [10000, 15000, 20000, 25000],
    "Expenses": [8000, 12000, 18000, 22000]
})
data["Profit"] = data["Revenue"] - data["Expenses"]

latest = data.iloc[-1] #last month data
previous = data.iloc[-2] #previous month data

col1, col2, col3 = st.columns(3)
for col , name in zip([col1, col2, col3], ["Revenue", "Expenses", "Profit"]):
    change = int (latest[name] - previous[name])
    col.metric(
        name,
        f"${latest[name]}",
        f"{change}",
        delta_color="inverse" if name == "Expenses" else "normal",
        )
st.line_chart(data,x="Month",y=["Revenue","Expenses","Profit"])
