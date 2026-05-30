import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_excel("Random.xlsx")

st.text("ALL DATA SETS")
st.dataframe(df)

st.write("THE FIRST FIVE")
st.dataframe(df.head())

st.write("THE LAST FIVE")
st.dataframe(df.tail())

st.text("TOTAL SUM OF ENGLISH SCORE")
if st.button("Show all"):
   st.write(df["Eng"].sum())

st.text("ENGLISH PERFORMANCE")
st.line_chart(df["Eng"])


st.text("Maths PERFORMANCE")
st.bar_chart(df["Maths"])