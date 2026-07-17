import streamlit as st

st.title("Coffee taste Poll")

col1, col2 = st.columns(2)

with col1:
    st.header("Cold coffee")
    vote1 = st.button("Vote for cold coffee")

with col2:
    st.header("Black coffee")
    vote2 = st.button("Vote for Black coffee")
    
if vote1:
    st.success("thanks for voting cold coffee")    
elif vote2:
    st.success("thanks for voting Black coffee")    
    
name = st.sidebar.text_input("Enter your name")
coffee = st.sidebar.selectbox("choose your coffee",['cold coffee','black coffee','milk coffee','sugarless coffee'])  

st.write(f"Welcome {name} and your {coffee} is getting ready...........") 

with st.expander("Show coffee making instructions"):
    st.write("""
    1. take Boil water / milk 
    2. add sugar & your fav. flavor
    3. take with feel just like wow!!!         
                       
             
""")
   
st.markdown("# Welcome to Coffee Cafe")   
st.markdown('>> blockcode')