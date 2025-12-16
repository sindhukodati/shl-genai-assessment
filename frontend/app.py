import streamlit as st
import requests
API_URL = "https://shl-genai-api.onrender.com/recommend"


st.title("SHL GenAI Assessment Recommender")

query = st.text_area("Enter Job Description / Query")

if st.button("Get Recommendations"):
    response = requests.post(API_URL, json={"query": query})
    data = response.json()

    for r in data["recommended_assessments"]:
        st.subheader(r["name"])
        st.write("URL:", r["url"])
        st.write("Description:", r["description"])
