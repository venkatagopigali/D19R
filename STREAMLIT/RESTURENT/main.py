import streamlit as st
st.title("Prasad Biryani Shop",text_alignment='center')
a=st.button("Admin")
m=st.button("Menu")
c=st.button("Cart")
if a:
    st.switch_page("pages/login.py")
