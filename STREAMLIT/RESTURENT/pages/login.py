import streamlit as st
import pymysql 
conn=pymysql.connect(
    host='localhost',
    port=3306,
    user='root',
    password='gopi@1234',
    database='d19d20'
)
st.title("Admin Login Page")
cur=conn.cursor()
email=None
password=None
cur.execute("select * from admin where email=%s and password=%s",('sairam@gmail.com', 'ayushmanbhava'))
for i in cur:
    email=i[2]
    password=i[3]
e=st.text_input("Email")
p=st.text_input("Password")
b=st.button("Sumbit")
if b:
    if e==email and p==password:
        st.switch_page("pages/admin.py")
    else:
        st.write("invalid credentials ")