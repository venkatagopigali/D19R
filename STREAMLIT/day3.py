# import streamlit as st


# t=st.number_input("Enter temp in celcius ")
# result=(t*(9/5))+32
# bt=st.button("Submit")
# if bt:
#     st.write(result)
#     st.balloons()

# import numpy as np
# x1=st.number_input("Enter X1 :")
# y1=st.number_input("Enter Y1 :")
# x2=st.number_input("Enter X2 :")
# y2=st.number_input("Enter Y2 :")
# result=((x2-x1)**2)+((y2-y1)**2)
# re=np.sqrt(result)
# bt=st.button("Submit")
# if bt:
#     st.write(re)


# import pandas as pd
# import numpy as np
# data=pd.read_csv(r"Orders_2024_Jan_Jun.csv")
# print(data.columns)

# a=st.selectbox(label="select your first column",options=['OrderID', 'OrderDate', 'CustomerID', 'CustomerName', 'Region',
#        'ProductID', 'ProductName', 'Category', 'Quantity', 'Price',
#        'TotalAmount', 'PaymentMethod'],key='a')

# b=st.selectbox(label="select your second column",options=['OrderID', 'OrderDate', 'CustomerID', 'CustomerName', 'Region',
#        'ProductID', 'ProductName', 'Category', 'Quantity', 'Price',
#        'TotalAmount', 'PaymentMethod'],key='b')



# data=data[[a,b]]
# data['xy']=data[a]*data[b]
# data['x**2']=data[a]**2
# data['y**2']=data[b]**2
# n=data.shape[0]
# xy=data['xy'].sum()
# x=data[a].sum()
# y=data[b].sum()
# sum_x2=data['x**2'].sum()
# sum_y2=data['y**2'].sum()
# x2=x**2
# y2=y**2

# num=(n*xy)-(x*y)
# # print(num)
# den1=np.sqrt((n*sum_x2)-x2)
# den2=np.sqrt((n*sum_y2)-y2)
# den=den1*den2
# # print(den)
# result=num/den
# bt=st.button("Submit")
# if bt:
#     st.subheader("Correlation result")
#     st.write(result)


# data.corr()