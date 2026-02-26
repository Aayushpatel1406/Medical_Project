import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime, timedelta

conn = sqlite3.connect("medical_inventory.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS medicines (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    store_name TEXT,
    medicine_name TEXT,
    category TEXT,
    quantity INTEGER,
    expiry_date TEXT,
    price REAL
)
""")
conn.commit()

st.title("💊 Medical Inventory Management System")

store = st.text_input("Store Name")
medicine = st.text_input("Medicine Name")
category = st.text_input("Category")
quantity = st.number_input("Quantity", min_value=0)
expiry = st.date_input("Expiry Date")
price = st.number_input("Price", min_value=0.0)

if st.button("Add Medicine"):
    conn.execute(
        "INSERT INTO medicines (store_name, medicine_name, category, quantity, expiry_date, price) VALUES (?, ?, ?, ?, ?, ?)",
        (store, medicine, category, quantity, expiry, price)
    )
    conn.commit()
    st.success("Medicine Added Successfully")

df = pd.read_sql("SELECT * FROM medicines", conn)
st.subheader("📋 All Medicines")
st.dataframe(df)

st.subheader("⚠ Expiring in 30 Days")
if not df.empty:
    df["expiry_date"] = pd.to_datetime(df["expiry_date"]).dt.date
    today = datetime.today().date()
    limit = today + timedelta(days=30)

    expiring = df[df["expiry_date"] <= limit]
    st.dataframe(expiring)