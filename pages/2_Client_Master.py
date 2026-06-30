import streamlit as st
from database import (
    create_tables,
    add_client,
    get_clients,
    delete_client
)

create_tables()

st.title("👤 Client Master")

client_name = st.text_input("Client Name")
mobile = st.text_input("Mobile Number")

if st.button("Save"):

    if client_name.strip() == "":
        st.warning("Please Enter Client Name")

    else:
        add_client(client_name, mobile)
        st.success("Client Saved Successfully")
        st.rerun()

st.divider()

st.subheader("Available Clients")

clients = get_clients()

if len(clients) == 0:
    st.info("No Clients Found")

else:

    for client in clients:

        col1, col2, col3 = st.columns([4, 3, 1])

        with col1:
            st.write(client["client_name"])

        with col2:
            st.write(client["mobile"])

        with col3:
            if st.button("🗑", key=client["id"]):
                delete_client(client["id"])
                st.rerun()