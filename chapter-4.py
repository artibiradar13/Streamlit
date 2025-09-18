import streamlit as st #type:ignore
import pandas as pd # type: ignore

file =st.file_uploader("Upload the file",type=["excel","csv"])

if file:
    df=pd.read_csv(file)
    st.write("data preview",df.head(5))
    st.write("summary stats",df.describe())
    st.write("info",df.info())

else:
    st.write("failed loading")

if file:
    avtar =df["Avatar"].unique()
    selected_avtar=st.selectbox("select ur avatar:",avtar)
    filtered_data =df[df["Avatar"]==selected_avtar]
    st.dataframe(filtered_data)
