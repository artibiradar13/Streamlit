import streamlit as st # type: ignore

st.title("Programmers App")#heading
st.subheader("feadback for programming")
language=st.selectbox("your fav langauge: ",["java","python","c++","javascript",".net","others"])#dropdown menu
st.write(f'your fav language is {language}')
st.success("pragrammed")