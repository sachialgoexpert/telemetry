import streamlit as st
import requests

st.title("LangGraph Agent Demo")

question = st.text_input("Ask a question")

if st.button("Submit"):

    response = requests.get(
        "http://localhost:8000/ask",
        params={"question": question}
    )

    st.write(response.json()["answer"])