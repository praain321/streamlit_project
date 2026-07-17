import streamlit as st

st.title("Coder choice")
st.subheader("Welcome to the Coding Lovers")

st.write("choose your fav. programming language...")
lang=st.selectbox("My fav. language :",['select','python','Java','c++','c','R','HTML','CSS','JAVASCRIPT'])

st.success(f"your choice  {lang}  are Excellent.")