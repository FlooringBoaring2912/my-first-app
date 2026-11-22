import streamlit as st

st.title("🛒แอปพลิเคชั่นคำนวณส่วนลดสินค้าและ VAT")
st.write("นายกฤษณพันธุ์ ญาณมงคลศิลป์ เลขที่ 34  ม.4/5")

# 1. ข้อมูลนำเข้า (Input)
price = st.number_input("กรอกราคาเต็มของสินค้า (บาท):", min_value=0.0, value=0.0)
discount_percent = st.number_input("กรอกเปอร์เซ็นต์ส่วนลด (%):", min_value=0.0, max_value=100.0, value=0.0)

# 2. การประมวลผล (Process)
discount_amount = price * (discount_percent / 100)
vat = (price - discount_amount) * 0.07
net_price = (price - discount_amount) + vat

# 3. ข้อมูลส่งออก (Output)
st.write(f"• ราคาสินค้า: {price:.2f} บาท | ส่วนลด: {discount_percent:.2f}%")
st.header(f"• ส่วนลดที่คำนวณได้: {discount_amount:.2f} บาท")
st.header(f"• ภาษีมูลค่าเพิ่ม (VAT 7%): **{vat:.2f}** บาท")
st.header(f"• ราคาสุทธิที่ต้องจ่าย: **{net_price:.2f}** บาท")
