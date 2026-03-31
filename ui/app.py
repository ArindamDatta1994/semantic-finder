import streamlit as st
import requests

st.title("📚 Semantic Finder")

query = st.text_input("Enter your query")

if st.button("Search"):
    if not query.strip():
        st.warning("Enter a query")
    else:
        res = requests.get(
            "http://localhost:8000/search",
            params={"query": query}
        )

        results = res.json()["results"]

        for r in results:
            st.write("📄", r["text"])
            st.write("📊 Score:", r["score"])
            st.write("---")