import streamlit as st 
import pandas as pd 
import matplotlib.pyplot as plt
st.title("Bank DashBoard",text_alignment="center")
data=pd.read_csv(r"bank.csv")
data1=pd.read_excel(r"bank2.xlsx")
data=pd.concat([data,data1],ignore_index=True)
'''['Transaction_ID', 'Date', 'Customer_ID', 'Gender', 'Age_Group', 'City',
       'Account_Type', 'Transaction_Type', 'Channel', 'Amount_INR', 'Status']'''
a=st.selectbox(label="Select Categorical column ",options=['Transaction_ID', 'Date', 'Customer_ID', 'Gender', 'Age_Group', 'City',
       'Account_Type', 'Transaction_Type', 'Channel', 'Amount_INR', 'Status'])

b=st.selectbox(label="Select contineous column ",options=['Transaction_ID', 'Date', 'Customer_ID', 'Gender', 'Age_Group', 'City',
       'Account_Type', 'Transaction_Type', 'Channel', 'Amount_INR', 'Status'])

plt.bar(data[a],data[b])
plt.xlabel(a)
plt.ylabel(b)
plt.title(f"{a} wise {b}")
st.pyplot(plt)

d1=data[['Status','Transaction_Type']].groupby('Status').count()
d1=d1.reset_index()
plt.pie(d1['Transaction_Type'],labels=d1['Status'],autopct='%1.2f%%')
plt.title("status wise transaction type count")
plt.xlabel("Status")
plt.ylabel("tran_count")
st.pyplot(plt)

