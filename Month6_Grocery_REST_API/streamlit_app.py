"""Streamlit catalog for the Month 6 Grocery Store project."""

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
        CREATE TABLE IF NOT EXISTS store_item (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(160) NOT NULL,
            category VARCHAR(100) NOT NULL,
            brand VARCHAR(100),
            price DECIMAL NOT NULL,
            description TEXT,
            stock_quantity INTEGER NOT NULL DEFAULT 0,
            image_url VARCHAR(200),
            discount DECIMAL NOT NULL DEFAULT 0,
            expiry_date DATE
        )
        """
    )

    existing_columns = {
        row["name"] for row in conn.execute("PRAGMA table_info(store_item)")
    }
    migrations = {
        "brand": "ALTER TABLE store_item ADD COLUMN brand VARCHAR(100)",
        "description": "ALTER TABLE store_item ADD COLUMN description TEXT",
        "stock_quantity": (
            "ALTER TABLE store_item "
            "ADD COLUMN stock_quantity INTEGER NOT NULL DEFAULT 0"
        ),
        "image_url": "ALTER TABLE store_item ADD COLUMN image_url VARCHAR(200)",
        "discount": (
            "ALTER TABLE store_item "
            "ADD COLUMN discount DECIMAL NOT NULL DEFAULT 0"
        ),
        "expiry_date": "ALTER TABLE store_item ADD COLUMN expiry_date DATE",
    }

    for column, statement in migrations.items():
        if column not in existing_columns:
            conn.execute(statement)

    conn.commit()
    conn.close()


initialize_database()

st.set_page_config(page_title="Grocery Store", page_icon=":shopping_trolley:", layout="wide")
st.title("Grocery Store Management")

catalog, inventory = st.tabs(["Catalog", "Add item"])

with catalog:
    search = st.text_input("Search item, category, or brand")
    query = """
        SELECT name, category, brand, price, discount, stock_quantity, expiry_date
        FROM store_item
        WHERE name LIKE ? OR category LIKE ? OR brand LIKE ?
        ORDER BY name
    """

    conn = get_connection()
    items = [
        dict(row)
        for row in conn.execute(query, tuple([f"%{search}%"] * 3))
    ]
    conn.close()

    if items:
        st.dataframe(items, use_container_width=True, hide_index=True)
    else:
        st.info("No grocery items match your search.")

with inventory:
    with st.form("item", clear_on_submit=True):
        name = st.text_input("Item name")
        category = st.text_input("Category")
        brand = st.text_input("Brand")
        price = st.number_input("Price", min_value=0.0)
        stock = st.number_input("Stock", min_value=0, step=1)
        discount = st.number_input("Discount (%)", min_value=0.0, max_value=100.0)
        submitted = st.form_submit_button("Add item", type="primary")

    if submitted:
        if not all((name.strip(), category.strip())):
            st.error("Item name and category are required.")
        else:
            conn = get_connection()
            conn.execute(
                """
                INSERT INTO store_item(
                    name, category, brand, price, stock_quantity, discount
                )
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    name.strip(),
                    category.strip(),
                    brand.strip(),
                    price,
                    stock,
                    discount,
                ),
            )
            conn.commit()
            conn.close()
            st.success("Item added.")
