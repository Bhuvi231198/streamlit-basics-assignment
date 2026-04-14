import streamlit as st
import pandas as pd

st.title("Sales Dashboard")
st.subheader("Simple sales summary with category filter")

data = {
    "Product": ["Laptop", "Phone", "Tablet", "Headphones", "Monitor"],
    "Category": ["Electronics", "Electronics", "Electronics", "Accessories", "Accessories"],
    "Sales": [1200, 800, 300, 150, 400]
}

df = pd.DataFrame(data)
st.sidebar.header("Filter options")
category = st.sidebar.selectbox("Select category", df["Category"].unique())

filtered_df = df[df["Category"] == category]
st.dataframe(filtered_df)
st.line_chart(filtered_df["Sales"])