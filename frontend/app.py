import streamlit as st
import requests

st.title("📄 KYC/Loan Document Processing Demo")

uploaded_file = st.file_uploader("Upload a document (text only for demo)", type=["txt"])

if uploaded_file is not None:
    st.write("File uploaded:", uploaded_file.name)
    if st.button("Process Document"):
        files = {"file": uploaded_file.getvalue()}
        response = requests.post("http://backend:8000/extract", files={"file": uploaded_file})
        if response.status_code == 200:
            st.json(response.json())
        else:
            st.error("Failed to process document")
