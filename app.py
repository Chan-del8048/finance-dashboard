import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Company Finance Dashboard")

data = pd.read_csv("data.csv")
data.columns = data.columns.str.strip()
data["Profit"] = data["Revenue"] - data["Expenses"]

month = st.sidebar.selectbox("Select Month:",data["Month"])
idx = data[data["Month"] == month].index[0]

latest = data.iloc[idx] #last month data
if idx == 0:
    previous = latest
else:    
    previous = data.iloc[idx - 1] #previous month data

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
categories = pd.read_csv("expense_categories.csv")
total_expense=categories["Amount"].sum()
st.metric("Total Expense:",f"${total_expense}")
fig=px.pie(categories,names="Category",values="Amount")
st.plotly_chart(fig)
