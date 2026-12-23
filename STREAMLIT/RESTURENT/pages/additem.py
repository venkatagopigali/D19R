import streamlit as st 
import pymysql 
conn=pymysql.connect(
    host='localhost',
    port=3306,
    user='root',
    password='gopi@1234',
    database='d19d20'
)
cur=conn.cursor()
st.title("Add Item ")
i=st.text_input("Item name")
q=st.text_input("Quantity")
p=st.number_input("Price")
b=st.button("Submit")
if b:
    cur.execute("insert into item values(%s,%s,%s)",(i,q,p))
    conn.commit()