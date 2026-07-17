import streamlit as st
import pandas as pd

st.title("DATA ka DashBoard")

file = st.file_uploader("upload your csv file", type=["csv"])
 
if file:
    df= pd.read_csv(file)
    st.subheader("Data preview")
    st.dataframe(df)
    
if file:
    st.subheader("Summary Stats")
    st.write(df.describe())    
    
if file:
    City = df["City"].unique()
    selected_city = st.selectbox("filter by cities", City)   
    filter_data = df[df["City"]== selected_city]
    st.dataframe(filter_data) 