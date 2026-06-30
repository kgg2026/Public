import streamlit as st

st.set_page_config(
    page_title="FD Manager",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 FD Manager")

st.markdown("## Welcome")

st.write("""
इस Software में आपका स्वागत है।

👈 Left Sidebar से कोई Module चुनें।

### उपलब्ध Modules

- 🏦 Bank Master
- 👤 Client Master
- 💰 FD Entry
- 📊 Reports
""")