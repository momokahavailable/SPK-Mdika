import streamlit as st
import math

def main():
    st.set_page_config(
        page_title="Aplikasi Multi-Fitur",
        page_icon="🔧",
        layout="wide"
    )
    
    st.title("🔧 Aplikasi Multi-Fitur")
    st.markdown("---")
    
    # Sidebar untuk navigasi
    st.sidebar.title("📋 Menu Navigasi")
    fitur = st.sidebar.selectbox(
        "Pilih Fitur:",
        ["🧮 Kalkulator", "🌡️ Konversi Suhu", "📊 Deret Fibonacci"]
    )
    
    if fitur == "🧮 Kalkulator":
        kalkulator()
    elif fitur == "🌡️ Konversi Suhu":
        konversi_suhu()
    elif fitur == "📊 Deret Fibonacci":
        fibonacci()

def kalkulator():
    st.header("🧮 Kalkulator Sederhana")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        operand1 = st.number_input("Operand Pertama:", value=0.0, format="%.2f")
    
    with col2:
        operator = st.selectbox(
            "Pilih Operator:",
            ["+", "-", "×", "÷", "^", "√", "%"]
        )
    
    with col3:
        if operator != "√":
            operand2 = st.number_input("Operand Kedua:", value=0.0, format="%.2f")
        else:
            operand2 = 0  # Tidak diperlukan untuk akar kuadrat
            st.write("") # Spacer
            st.info("Akar kuadrat hanya memerlukan satu operand")
    
    if st.button("🔢 Hitung", type="primary"):
        try:
            if operator == "+":
                hasil = operand1 + operand2
            elif operator == "-":
                hasil = operand1 - operand2
            elif operator == "×":
                hasil = operand1 * operand2
            elif operator == "÷":
                if operand2 == 0:
                    st.error("❌ Error: Pembagian dengan nol tidak diperbolehkan!")
                    return
                hasil = operand1 / operand2
            elif operator == "^":
                hasil = operand1 ** operand2
            elif operator == "√":
                if operand1 < 0:
                    st.error("❌ Error: Tidak dapat menghitung akar kuadrat dari bilangan negatif!")
                    return
                hasil = math.sqrt(operand1)
            elif operator == "%":
                if operand2 == 0:
                    st.error("❌ Error: Modulo dengan nol tidak diperbolehkan!")
                    return
                hasil = operand1 % operand2
            
            # Tampilkan hasil
            if operator == "√":
                st.success(f"✅ Hasil: √{operand1} = {hasil:.4f}")
            else:
                st.success(f"✅ Hasil: {operand1} {operator} {operand2} = {hasil:.4f}")
                
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

def konversi_suhu():
    st.header("🌡️ Konversi Suhu")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Input")
        nilai_input = st.number_input("Masukkan nilai suhu:", value=0.0, format="%.2f")
        satuan_asal = st.selectbox(
            "Dari satuan:",
            ["Celsius (°C)", "Reamur (°R)", "Fahrenheit (°F)"]
        )
    
    with col2:
        st.subheader("Output")
        satuan_tujuan = st.selectbox(
            "Ke satuan:",
            ["Celsius (°C)", "Reamur (°R)", "Fahrenheit (°F)"]
        )
    
    if st.button("🔄 Konversi", type="primary"):
        try:
            # Konversi ke Celsius terlebih dahulu
            if "Celsius" in satuan_asal:
                celsius = nilai_input
            elif "Reamur" in satuan_asal:
                celsius = nilai_input * 5/4
            elif "Fahrenheit" in satuan_asal:
                celsius = (nilai_input - 32) * 5/9
            
            # Konversi dari Celsius ke satuan tujuan
            if "Celsius" in satuan_tujuan:
                hasil = celsius
            elif "Reamur" in satuan_tujuan:
                hasil = celsius * 4/5
            elif "Fahrenheit" in satuan_tujuan:
                hasil = celsius * 9/5 + 32
            
            # Tampilkan hasil
            satuan_asal_short = satuan_asal.split("(")[1].replace(")", "")
            satuan_tujuan_short = satuan_tujuan.split("(")[1].replace(")", "")
            
            st.success(f"✅ Hasil Konversi: {nilai_input:.2f}{satuan_asal_short} = {hasil:.2f}{satuan_tujuan_short}")
            
            # Tampilkan semua konversi
            st.subheader("📊 Konversi ke Semua Satuan")
            
            # Hitung semua satuan
            celsius_val = celsius
            reamur_val = celsius * 4/5
            fahrenheit_val = celsius * 9/5 + 32
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Celsius", f"{celsius_val:.2f}°C")
            with col2:
                st.metric("Reamur", f"{reamur_val:.2f}°R")
            with col3:
                st.metric("Fahrenheit", f"{fahrenheit_val:.2f}°F")
                
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

def fibonacci():
    st.header("📊 Deret Fibonacci")
    
    n = st.number_input(
        "Masukkan nilai n (jumlah bilangan Fibonacci yang diinginkan):",
        min_value=1,
        max_value=100,
        value=10,
        step=1
    )
    
    if st.button("🔢 Generate Fibonacci", type="primary"):
        try:
            # Generate deret Fibonacci
            fib_sequence = generate_fibonacci(int(n))
            
            # Tampilkan hasil
            st.success(f"✅ Deret Fibonacci dengan {int(n)} bilangan:")
            
            # Tampilkan dalam format yang rapi
            fib_str = ", ".join(map(str, fib_sequence))
            st.code(fib_str, language="text")
            
            # Tampilkan statistik
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Bilangan", len(fib_sequence))
            with col2:
                st.metric("Bilangan Terkecil", min(fib_sequence))
            with col3:
                st.metric("Bilangan Terbesar", max(fib_sequence))
            with col4:
                st.metric("Jumlah Total", sum(fib_sequence))
            
            # Tampilkan dalam bentuk tabel untuk n <= 20
            if n <= 20:
                st.subheader("📋 Detail Deret")
                import pandas as pd
                
                df = pd.DataFrame({
                    'Posisi': range(1, len(fib_sequence) + 1),
                    'Nilai Fibonacci': fib_sequence
                })
                st.dataframe(df, use_container_width=True)
            
            # Tampilkan chart untuk visualisasi (jika n <= 30)
            if n <= 30:
                st.subheader("📈 Visualisasi Deret Fibonacci")
                import pandas as pd
                
                df_chart = pd.DataFrame({
                    'Posisi': range(1, len(fib_sequence) + 1),
                    'Nilai': fib_sequence
                })
                st.line_chart(df_chart.set_index('Posisi'))
                
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

def generate_fibonacci(n):
    """Generate deret Fibonacci hingga n bilangan"""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib_sequence = [0, 1]
    for i in range(2, n):
        next_fib = fib_sequence[i-1] + fib_sequence[i-2]
        fib_sequence.append(next_fib)
    
    return fib_sequence

if __name__ == "__main__":
    main()