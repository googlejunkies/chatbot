import streamlit as st

st.header("My FIrst Chatbot")

with st.sidebar:
    st.title("Your Documents")
    file = st.file_uploader("Upload a pdf file and start asking questions", type="pdf")


st.text_input("Type your question here")