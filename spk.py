import streamlit as st

# Judul aplikasi
st.title("🌸 Aplikasi Sederhana🌸")
st.write("Sederhana, mudah dan bermanfaat ✨")

# Navigasi fitur
menu = st.sidebar.radio("Pilih Fitur:", ["Kalkulator", "Konversi Suhu", "Deret Fibonacci"])

# ======================= FITUR 1: KALKULATOR =======================
if menu == "Kalkulator":
    st.subheader("🧮 Kalkulator Sederhana")
    st.write("Masukkan dua angka, pilih operator, lalu lihat hasilnya")

    a = st.number_input("Masukkan angka pertama:", value=0.0)
    b = st.number_input("Masukkan angka kedua:", value=0.0)
    operator = st.selectbox("Pilih operator:", ["+", "-", "×", "÷"])

    if st.button("Hitung ✨"):
        if operator == "+":
            hasil = a + b
        elif operator == "-":
            hasil = a - b
        elif operator == "×":
            hasil = a * b
        elif operator == "÷":
            if b != 0:
                hasil = a / b
            else:
                hasil = "Error: Tidak bisa dibagi 0"
        st.success(f"Hasil: {hasil}")

# ======================= FITUR 2: KONVERSI SUHU =======================
elif menu == "Konversi Suhu":
    st.subheader("🌡️ Konversi Suhu")
    st.write("Masukkan nilai suhu dalam salah satu skala, lalu pilih konversi")

    pilihan = st.selectbox("Dari skala mana?", ["Celcius", "Reamur", "Fahrenheit"])
    nilai = st.number_input("Masukkan nilai suhu:", value=0.0)
    konversi_ke = st.selectbox("Konversi ke:", ["Celcius", "Reamur", "Fahrenheit"])

    if st.button("Konversi ✨"):
        hasil = None
        # Celcius
        if pilihan == "Celcius":
            if konversi_ke == "Celcius":
                hasil = nilai
            elif konversi_ke == "Reamur":
                hasil = (4/5) * nilai
            elif konversi_ke == "Fahrenheit":
                hasil = (9/5) * nilai + 32

        # Reamur
        elif pilihan == "Reamur":
            if konversi_ke == "Celcius":
                hasil = (5/4) * nilai
            elif konversi_ke == "Reamur":
                hasil = nilai
            elif konversi_ke == "Fahrenheit":
                hasil = (9/4) * nilai + 32

        # Fahrenheit
        elif pilihan == "Fahrenheit":
            if konversi_ke == "Celcius":
                hasil = (5/9) * (nilai - 32)
            elif konversi_ke == "Reamur":
                hasil = (4/9) * (nilai - 32)
            elif konversi_ke == "Fahrenheit":
                hasil = nilai

        st.success(f"Hasil konversi: {hasil} {konversi_ke}")

# ======================= FITUR 3: DERET FIBONACCI =======================
elif menu == "Deret Fibonacci":
    st.subheader("🔢 Deret Fibonacci")
    st.write("Masukkan jumlah n, lalu lihat deret angka cantikny")

    n = st.number_input("Masukkan jumlah n:", min_value=1, value=5, step=1)

    if st.button("Tampilkan Deret ✨"):
        deret = [0, 1]
        for i in range(2, n):
            deret.append(deret[-1] + deret[-2])
        st.success(f"Deret Fibonacci {n} angka: {deret[:n]}")
