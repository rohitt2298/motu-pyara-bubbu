from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Motu Pyara Bubbu ❤️", page_icon="💗", layout="wide")

html_path = Path(__file__).parent / "index.html"
if not html_path.exists():
    st.error("index.html is missing from the repository.")
else:
    html = html_path.read_text(encoding="utf-8")
    components.html(html, height=1800, scrolling=True)
