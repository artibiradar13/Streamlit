import streamlit as st # type: ignore
import datetime

st.title("Age Calculator")
current_date =datetime.date.today()
dob=st.date_input("enter your date of Birth", min_value=datetime.date(1900, 1, 1),max_value=current_date)


age=current_date.year-dob.year

st.write(f"your age is {age}")
