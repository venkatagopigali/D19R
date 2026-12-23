import streamlit as st 
# import pandas as pd
# import matplotlib.pyplot as plt
# a=st.radio(label="Gender",options=['Male',"Female","Others"])
# st.text("please select your skills ")
# a=st.checkbox("Pyhton")
# b=st.checkbox("SQL")
# c=st.checkbox("Stats")
# d=st.checkbox("PowerBI")
# e=st.checkbox("What not")
# a=st.selectbox(label="State",options=['Bihar','Assam',"Goa",'AP',"TG","Maharastra","Mumbai"])

# data=pd.read_csv(r"Orders_2024_Jan_Jun.csv")
# d1=data[['Region','Category']].groupby('Region').count()
# d1=d1.reset_index()
# plt.bar(d1['Region'],d1['Category'],color='r',width=0.2)
# plt.title("Region wise category count")
# plt.xlabel("Region")
# plt.ylabel("Category count")
# st.pyplot(plt)
# a=st.file_uploader("Resume")
# st.title("Reg Form",text_alignment='center')
# a=st.text_input("Name")
# b=st.text_input("Email")
# c=st.text_input("password")
# bt=st.button("Submit")
# if bt:
#     st.write("Register successfully")
#     st.balloons()
    # st.switch_page("pages/login.py")


# a=st.chat_input("enter test")
# st.audio("ayushmaan_bhava.mp3")
# st.audio_input("mp3")
# st.video("DA_INTRO.mp4")

# st.toggle(label="wifi",value=True)
st.camera_input(label="Snap")