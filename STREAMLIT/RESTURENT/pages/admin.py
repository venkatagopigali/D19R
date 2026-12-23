import streamlit as st 
st.title("WELOCOME TO ADMIN ")
ai=st.button("Add Item")
ri=st.button("Remove item")

if ai:
    st.switch_page("pages/additem.py")