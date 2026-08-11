"""Streamlit deployment entry point for the feedback collector."""
from datetime import datetime
from pathlib import Path
import sqlite3

import streamlit as st

DB = Path(__file__).with_name("database.db")

def connection():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    conn.execute("""CREATE TABLE IF NOT EXISTS Feedback(
        id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, email TEXT NOT NULL,
        rating INTEGER NOT NULL, comments TEXT NOT NULL, date_submitted TEXT NOT NULL)""")
    return conn

st.set_page_config(page_title="Feedback Collector", page_icon="💬")
st.title("💬 Online Feedback Collector")
form_tab, dashboard_tab = st.tabs(["Submit feedback", "Dashboard"])

with form_tab:
    with st.form("feedback", clear_on_submit=True):
        name = st.text_input("Name")
        email = st.text_input("Email")
        rating = st.slider("Rating", 1, 5, 5)
        comments = st.text_area("Comments")
        submitted = st.form_submit_button("Submit", type="primary")
    if submitted:
        if not all((name.strip(), email.strip(), comments.strip())):
            st.error("Name, email, and comments are required.")
        else:
            conn = connection()
            conn.execute("INSERT INTO Feedback(name,email,rating,comments,date_submitted) VALUES(?,?,?,?,?)",
                         (name.strip(), email.strip(), rating, comments.strip(), datetime.now().isoformat(sep=" ", timespec="seconds")))
            conn.commit(); conn.close()
            st.success("Thank you! Your feedback was submitted.")

with dashboard_tab:
    conn = connection()
    rows = [dict(row) for row in conn.execute("SELECT * FROM Feedback ORDER BY id DESC")]
    conn.close()
    if rows:
        st.metric("Average rating", f"{sum(row['rating'] for row in rows) / len(rows):.2f} / 5")
        st.dataframe(rows, use_container_width=True, hide_index=True)
    else:
        st.info("No feedback has been submitted yet.")
