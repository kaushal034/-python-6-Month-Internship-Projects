"""Streamlit interface for the Month 1 Contact Book project."""

from pathlib import Path

import streamlit as st


DATA_FILE = Path(__file__).with_name("contacts.txt")


def load_contacts():
    """Return valid contacts stored in the local text file."""
    if not DATA_FILE.exists():
        return []

    contacts = []
    for line in DATA_FILE.read_text(encoding="utf-8").splitlines():
        parts = line.strip().split("|")
        if len(parts) == 3:
            contacts.append({"Name": parts[0], "Phone": parts[1], "Email": parts[2]})
    return contacts


def save_contact(name, phone, email):
    """Append one contact using the original project's text-file format."""
    with DATA_FILE.open("a", encoding="utf-8") as file:
        file.write(f"{name}|{phone}|{email}\n")


st.set_page_config(page_title="Contact Book", page_icon="📇", layout="centered")
st.title("📇 Contact Book")
st.caption("Month 1 — Python Fundamentals")

add_tab, contacts_tab = st.tabs(["Add contact", "View & search"])

with add_tab:
    st.subheader("Add a new contact")
    with st.form("add_contact", clear_on_submit=True):
        name = st.text_input("Name")
        phone = st.text_input("Phone")
        email = st.text_input("Email")
        submitted = st.form_submit_button("Save contact", type="primary")

    if submitted:
        name, phone, email = name.strip(), phone.strip(), email.strip()
        if not all((name, phone, email)):
            st.error("All fields are required.")
        elif any(contact["Phone"] == phone for contact in load_contacts()):
            st.error("A contact with this phone number already exists.")
        else:
            save_contact(name, phone, email)
            st.success("Contact added successfully.")

with contacts_tab:
    contacts = load_contacts()
    if not contacts:
        st.info("No contacts found. Add your first contact from the other tab.")
    else:
        query = st.text_input("Search by name, phone, or email")
        if query.strip():
            search_term = query.strip().lower()
            contacts = [
                contact for contact in contacts
                if search_term in contact["Name"].lower()
                or search_term in contact["Phone"].lower()
                or search_term in contact["Email"].lower()
            ]

        st.caption(f"{len(contacts)} contact(s) found")
        if contacts:
            st.dataframe(contacts, use_container_width=True, hide_index=True)
        else:
            st.warning("No matching contacts found.")
