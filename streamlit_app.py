import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(page_title="For Kakali ♡", page_icon="💗", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
<style>
#MainMenu,footer,header,[data-testid="stToolbar"],[data-testid="stDecoration"]{visibility:hidden!important;height:0!important}
.block-container{padding:0!important;max-width:100%!important}
iframe{border:0!important}
</style>
""",unsafe_allow_html=True)

page=Path(__file__).parent/"index.html"
if page.exists():
    components.html(page.read_text(encoding="utf-8"),height=4300,scrolling=True)
else:
    st.error("index.html is missing.")
