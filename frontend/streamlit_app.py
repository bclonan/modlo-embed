import streamlit as st
import requests

st.title("📁 Modlo Embedder")

uploaded = st.file_uploader("Upload file to embed as Modlo Grid")

if uploaded:
    res = requests.post("http://localhost:8000/upload", files={"file": uploaded})
    grid_id = res.json().get("grid_id")
    st.success(f"Uploaded as Grid ID: {grid_id}")
    embed_code = f'<iframe src="http://localhost:8000/file/{grid_id}" width="100%" height="100"></iframe>'
    st.code(embed_code, language="html")
    st.markdown(f"🔗 [Download file](http://localhost:8000/file/{grid_id})", unsafe_allow_html=True)