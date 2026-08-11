"""Streamlit deployment entry point for the Month 3 CRM."""
from pathlib import Path
import sqlite3

import streamlit as st

DB = Path(__file__).parent / "backend" / "instance" / "crm.db"

def connection():
    DB.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    conn.execute("""CREATE TABLE IF NOT EXISTS customer (
        id INTEGER PRIMARY KEY AUTOINCREMENT, name VARCHAR(120) NOT NULL, email VARCHAR(150),
        phone VARCHAR(40), company VARCHAR(120), notes TEXT)""")
    conn.execute("""CREATE TABLE IF NOT EXISTS lead (
        id INTEGER PRIMARY KEY AUTOINCREMENT, customer_id INTEGER NOT NULL, status VARCHAR(30) DEFAULT 'New',
        assigned_to INTEGER, notes TEXT)""")
    return conn

st.set_page_config(page_title="CRM System", page_icon="🤝", layout="wide")
st.title("🤝 CRM System")
customers_tab, leads_tab = st.tabs(["Customers", "Leads"])

with customers_tab:
    with st.form("customer", clear_on_submit=True):
        name = st.text_input("Customer name")
        email = st.text_input("Email")
        phone = st.text_input("Phone")
        company = st.text_input("Company")
        notes = st.text_area("Notes")
        add_customer = st.form_submit_button("Add customer", type="primary")
    if add_customer:
        if not name.strip(): st.error("Customer name is required.")
        else:
            conn = connection(); conn.execute("INSERT INTO customer(name,email,phone,company,notes) VALUES(?,?,?,?,?)", (name.strip(), email.strip(), phone.strip(), company.strip(), notes.strip())); conn.commit(); conn.close(); st.success("Customer added.")
    conn = connection(); customers = [dict(row) for row in conn.execute("SELECT * FROM customer ORDER BY id DESC")]; conn.close()
    st.dataframe(customers, use_container_width=True, hide_index=True) if customers else st.info("No customers yet.")

with leads_tab:
    conn = connection(); customer_rows = [dict(row) for row in conn.execute("SELECT id, name FROM customer ORDER BY name")]; conn.close()
    if not customer_rows:
        st.info("Add a customer before creating a lead.")
    else:
        choices = {f"{row['name']} (#{row['id']})": row['id'] for row in customer_rows}
        with st.form("lead", clear_on_submit=True):
            customer_label = st.selectbox("Customer", choices)
            status = st.selectbox("Status", ["New", "Contacted", "Qualified", "Won", "Lost"])
            notes = st.text_area("Lead notes")
            add_lead = st.form_submit_button("Add lead", type="primary")
        if add_lead:
            conn = connection(); conn.execute("INSERT INTO lead(customer_id,status,notes) VALUES(?,?,?)", (choices[customer_label], status, notes.strip())); conn.commit(); conn.close(); st.success("Lead added.")
    conn = connection(); leads = [dict(row) for row in conn.execute("SELECT lead.id, customer.name AS customer, lead.status, lead.notes FROM lead JOIN customer ON customer.id=lead.customer_id ORDER BY lead.id DESC")]; conn.close()
    st.dataframe(leads, use_container_width=True, hide_index=True) if leads else st.info("No leads yet.")
