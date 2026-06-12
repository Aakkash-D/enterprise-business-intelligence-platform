import streamlit as st
import pandas as pd

st.title("🧹 Data Cleaning")

messy = pd.read_csv("data/messy_data.csv")
clean = pd.read_csv("data/cleaned_sales.csv")

st.subheader("Messy Dataset")
st.dataframe(messy.head())

st.subheader("Cleaned Dataset")
st.dataframe(clean.head())

st.success("Data cleaning completed successfully.")