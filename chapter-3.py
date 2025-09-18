import streamlit as st # type: ignore

st.title("Chai taste Poll")

col1,col2 =st.columns(2)

with col1:
    st.header("Masala chai")
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS6h7SrY_vYWyfLxtPxTUN_RBPvkGkzjVTrug&s",width=200)
    vote1 =st.button("vote Masala chai")

with col2:
    st.header("adrak chai")
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSIlmX3TPZ8F9zXkoet0jkZnBcrhbXAT656SQ&s",width=100)
    vote2 =st.button("vote adrak chai")

if vote1:
    st.success("voted for masala chai")
elif vote2:
    st.success("voted for adrak chai")

name =st.sidebar.text_input("enter ur name")
tea =st.sidebar.selectbox("choose ur chai",["masalachai","ADRAK CHAI"])
if name:
   st.write(f"{name} ur {tea} is breawing")

with st.expander("chai recepie"):
    st.write("""
1. add water
             2.add masala,tea
             3. add milk
             4. add
""")