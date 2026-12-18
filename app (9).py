import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="Online Stationery Store",
    page_icon="📚"
)

#กำหนดราคาตั๋ว
prices = {
    "สมุด":20,
    "ปากกา":10,
    "ดินสอ":5,
    "ยางลบ":5
}

#แสดงหัวข้อเว็บไซต์
st.title("📚Online Stationery Store")
st.write("ระบบสั่งจองเครื่องเขียนออนไลน์")

st.divider()

#แสดงประเภทตั๋ว
st.subheader("รายการเครื่องเขียน")
col1, col2, col3, col4 = st.columns(4)
with col1:
  st.info("สมุด")
  st.write("20 บาท")

with col2:
  st.info("ปากกา")
  st.write("10 บาท")

with col3:
  st.info("ดินสอ")
  st.write("5 บาท")

with col4:
  st.info("ยางลบ")
  st.write("5 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งจองสินค้า")
name = st.text_input("ชื่อผู้จอง")
ticket = st.selectbox(
    "เลือกเครื่องเขียน",
    ["สมุด","ปากกา","ดินสอ","ยางลบ"]
)
quantity = st.number_input(
    "จำนวนสินค้า",
    min_value =1,
    max_value =50,
    value =1
)

#คำนวณราคาตั๋ว
price = prices[product]
total = price * quantity

st.write("ราคาต่อชิ้น: ",price,"บาท")
st.write("จำนวน: ",quantity,"ชิ้น")
st.subheader(f"ราคารวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งจอง"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้จอง")
  else:
    st.success("จองสินค้าเรียบร้อยแล้ว!")

    st.subheader("สรุปรายการจอง")

    st.write("ชื่อผู้จอง:",name)
    st.write("สินค้า:",product)
    st.write("จำนวน:",quantity,"ชิ้น")
    st.write("ราคาต่อชิ้น:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("Online Stationery Store")
