from pathlib import Path

import streamlit as st

st.set_page_config(page_title="منبه الحركة", page_icon="⏰", layout="centered")
st.markdown(
    "<style>.block-container{padding:3rem 0 0;max-width:600px}</style>",
    unsafe_allow_html=True,
)

# نفس تطبيق الويب الموجود في docs/ معروض جوه Streamlit
page = Path(__file__).parent / "docs" / "index.html"
st.iframe(page.read_text(encoding="utf-8"), height=820)
