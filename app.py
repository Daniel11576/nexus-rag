import sys
import streamlit as st

sys.path.append("src")
from generation import answer
from pathlib import Path
from vector_store import index_pdf
from hybrid import load

uploaded = st.sidebar.file_uploader("Add a PDF", type="pdf")
if uploaded and st.sidebar.button("Index PDF"):
    path = Path("data/raw") / uploaded.name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(uploaded.getvalue())
    try:
        index_pdf(str(path))
        load()
        st.sidebar.success(f"Added {uploaded.name}")
    except Exception as error:
        st.sidebar.error(f"Could not index it: {error}")

st.title("NEXUS")
st.caption("Ask questions about my indexed notes")

question = st.chat_input("Ask a question")
if question:
    st.chat_message("user").write(question)
    with st.spinner("Searching your notes..."):
        reply, sources = answer(question)
    st.chat_message("assistant").write(reply)
    for label, text in sources:
        with st.expander(label):
            st.text(text)