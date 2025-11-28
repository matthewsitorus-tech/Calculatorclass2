import streamlit as st

st.title("🧮 Kalkulator Sederhana")

# Input angka
num1 = st.number_input("Masukkan angka pertama:", format="%.10f")
num2 = st.number_input("Masukkan angka kedua:", format="%.10f")

# Pilihan operasi
operation = st.selectbox(
    "Pilih operasi:",
    ("Tambah (+)", "Kurang (-)", "Kali (×)", "Bagi (÷)")
)

# Tombol hitung
if st.button("Hitung"):
    if operation == "Tambah (+)":
        result = num1 + num2
    elif operation == "Kurang (-)":
        result = num1 - num2
    elif operation == "Kali (×)":
        result = num1 * num2
    elif operation == "Bagi (÷)":
        if num2 == 0:
            result = "Error: Tidak bisa membagi dengan nol."
        else:
            result = num1 / num2

    st.success(f"Hasil: {result}")