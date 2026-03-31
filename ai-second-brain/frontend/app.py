import streamlit as st
import os
import requests

st.set_page_config(page_title="AI Second Brain", layout="wide")

# --- FIXED CSS LOADING ---
css_path = os.path.join(os.path.dirname(__file__), "styles.css")
if os.path.exists(css_path):
    with open(css_path, "r", encoding="utf-8") as f:
        css_content = f.read()
        st.markdown(f"<style>{css_content}</style>", unsafe_allow_html=True)

st.title("🧠 AI Second Brain")

error_input = st.text_area("Paste Traceback:", height=200)
code_context = st.text_area("Relevant Code (Optional):")

if st.button("Analyze Error"):
    if error_input:
        payload = {"error": error_input, "code_context": code_context}
        try:
            # Assumes backend is running on port 8000
            response = requests.post("http://127.0.0.1:8000/analyze-error", json=payload)
            if response.status_code == 200:
                st.success("Analysis Complete!")
                st.json(response.json())
            else:
                st.error(f"Backend Error: {response.text}")
        except Exception as e:
            st.error(f"Could not connect to backend: {e}")
    else:
        st.warning("Please enter an error message.")