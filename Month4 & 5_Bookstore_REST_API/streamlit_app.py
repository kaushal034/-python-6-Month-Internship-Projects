"""Streamlit catalog for the Month 4 Bookstore project."""

from pathlib import Path
import sqlite3

import streamlit as st


DB = Path(__file__).with_name("db.sqlite3")


def get_connection():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS store_book (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title VARCHAR(200) NOT NULL,
            authors VARCHAR(300) NOT NULL,
            genre VARCHAR(100) NOT NULL,
            isbn VARCHAR(30) UNIQUE NOT NULL,
            price DECIMAL NOT NULL,
            description TEXT,
            stock_quantity INTEGER NOT NULL DEFAULT 0,
            image_url VARCHAR(200)
        )
        """
    )

    existing_columns = {
        row["name"] for row in conn.execute("PRAGMA table_info(store_book)")
    }
    migrations = {
        "description": "ALTER TABLE store_book ADD COLUMN description TEXT",
        "stock_quantity": (
            "ALTER TABLE store_book "
            "ADD COLUMN stock_quantity INTEGER NOT NULL DEFAULT 0"
        ),
        "image_url": "ALTER TABLE store_book ADD COLUMN image_url VARCHAR(200)",
    }

    for column, statement in migrations.items():
        if column not in existing_columns:
            conn.execute(statement)

    conn.commit()
    conn.close()


initialize_database()

st.set_page_config(page_title="Bookstore", page_icon=":books:", layout="wide")
st.title("Bookstore Management")

catalog, inventory = st.tabs(["Catalog", "Add book"])

with catalog:
    search = st.text_input("Search title, author, or genre")
    query = """
        SELECT title, authors, genre, isbn, price, stock_quantity
        FROM store_book
        WHERE title LIKE ? OR authors LIKE ? OR genre LIKE ?
        ORDER BY title
    """

    conn = get_connection()
    books = [
        dict(row)
        for row in conn.execute(query, tuple([f"%{search}%"] * 3))
    ]
    conn.close()

    if books:
        st.dataframe(books, use_container_width=True, hide_index=True)
    else:
        st.info("No books match your search.")

with inventory:
    with st.form("book", clear_on_submit=True):
        title = st.text_input("Title")
        authors = st.text_input("Author(s)")
        genre = st.text_input("Genre")
        isbn = st.text_input("ISBN")
        price = st.number_input("Price", min_value=0.0)
        stock = st.number_input("Stock", min_value=0, step=1)
        submitted = st.form_submit_button("Add book", type="primary")

    if submitted:
        if not all((title.strip(), authors.strip(), genre.strip(), isbn.strip())):
            st.error("Title, author, genre, and ISBN are required.")
        else:
            try:
                conn = get_connection()
                conn.execute(
                    """
                    INSERT INTO store_book(
                        title, authors, genre, isbn, price, stock_quantity
                    )
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (
                        title.strip(),
                        authors.strip(),
                        genre.strip(),
                        isbn.strip(),
                        price,
                        stock,
                    ),
                )
                conn.commit()
                conn.close()
                st.success("Book added.")
            except sqlite3.IntegrityError:
                st.error("That ISBN already exists.")
