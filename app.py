import sys
import streamlit as st

sys.path.append("src")
from generation import answer

st.title("NEXUS")
st.caption("Ask questions about my indexed notes")

question = st.chat_input("Ask a question")
if question:
    st.chat_message("user").write(question)
    with st.spinner("Searching your notes..."):
     reply, sources = answer(question)
    st.chat_message("assistant").write(reply)
    for page, text in sources:
        with st.expander(f"Retrieved passage, page {page}"):
            st.text(text)