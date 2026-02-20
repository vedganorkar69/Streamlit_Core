import streamlit as st
import pandas as pd
import numpy as np

#Normal
st.title("My First Streamlit App")
st.write("Hello Students")
st.text("Let's Start")

#Button
name = st.text_input("Enter Name:")

if st.button("Greet"):
    st.success(f"Hello, {name}!")

#Chart and Bar
df = pd.DataFrame(np.random.randn(10, 2),columns=['A','B'])          

st.line_chart(df)
st.bar_chart(df)

#image and video
st.sidebar.title("Navigation")
st.image("https://img.freepik.com/premium-photo/satellite-image-india-night-showing-lights-india_926199-4250160.jpg",width=1000)
st.video("https://youtu.be/sRWcJrMTtMI",width=1000)

#Upload file
upload_file = st.file_uploader("Upload a file", type=['csv','xlsx'])

if upload_file:
    df = pd.read_csv(upload_file)
    st.dataframe(df)

#Text and Markdown Formatting
st.header("This is a header")
st.subheader("This is a Subheader")
st.markdown("**Bold**, *Italic*, 'Code', [Link](https://streamlit.io)")
st.code("for i in range(5):print(i)", language='python')

#Input Widgets in streamlit
st.text_input("Enter your name")
st.text_area("Enter your message")
st.number_input("Enter your age", min_value=0, max_value=100)
st.date_input("Enter your birth date")
st.time_input("Enter your birth time")
st.selectbox("Select your gender", ["Male", "Female", "Other"])
st.radio("Select your gender", ["Male", "Female", "Other"])
st.checkbox("I agree to the terms and conditions")
st.slider("Select your age", 18, 60)
st.multiselect("Select your hobbies", ["Reading", "Writing", "Coding", "Gaming"])
st.button("Submit")

#Conditional Display
if st.checkbox("Show Details"):
    st.info("These are the details")


#Radio based view switching
option = st.radio("Select your view", ["Table", "Chart"])

if option == "Show Chart":
    st.write("Chart would appear here")
else:
    st.write("Table would appear here")


#forms in streamlit
with st.form("my_form"):
    username = st.text_input("Enter your Username")
    password = st.text_input("Enter your Password", type="password")
    submit = st.form_submit_button("Submit")


    if submit:
        st.success(f"Welcome, {username}!")

