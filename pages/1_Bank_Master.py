import streamlit as st
from database import create_tables, add_bank, get_banks, delete_bank

create_tables()

st.title("🏦 Bank Master")

bank_name = st.text_input("Bank Name")

if st.button("Save"):

    if bank_name.strip() == "":
        st.warning("Please Enter Bank Name")
    else:
        add_bank(bank_name)
        st.success("Bank Saved Successfully")
        st.rerun()

st.divider()

st.subheader("Available Banks")

banks = get_banks()

if len(banks) == 0:
    st.info("No Banks Found")
else:

    for bank in banks:

        col1, col2 = st.columns([6,1])

        with col1:
            st.write(bank["bank_name"])

        with col2:
            if st.button("🗑", key=bank["id"]):
                delete_bank(bank["id"])
                st.rerun()