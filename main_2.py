import streamlit as st

st.title("Coffee makar app")
if st.button("make coffee"):
    st.success("your coffee is being brewed")
    

coffee_type = st.radio("Pick your coffee base : ",["Black coffee","Milk coffee",
                                                   "chocalate cofffee","cold coffee","Almond coffee"]) 

st.write(f"selected base :{coffee_type}")

add_flavor = st.checkbox("add flavor")

if add_flavor:
    st.write("Flavor added to your coffee")
    
flavor = st.selectbox("choose flavor : ",['Elaichi','Tulsi','honey','almond','ice with crime'])
st.write(f"selected flavour : {flavor}.")

sugar = st.slider("sugar spoon", 0,5,1)
st.write(f"selected sugar spoon {sugar}")

cups = st.number_input("How many cups", min_value=1,max_value=10)
st.write(f"selected sugar spoon {cups}")

name = st.text_input("Enter your name")
if name:
    st.write(f"Welcome, {name} ! your coffee on the way....")
    
dob = st.date_input("select your date of birht")
st.write(f"your date of birth {dob}")