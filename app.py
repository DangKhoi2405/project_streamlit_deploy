import streamlit as st
import json
import os

file_name = "du_lieu_san_pham.json"

if os.path.exists(file_name):
    try:
        with open(file_name, "r", encoding="utf-8") as file_json:
            data = json.load(file_json)
            if isinstance(data, dict):
                st.session_state.lst_san_pham = [data]
            elif isinstance(data, list):
                st.session_state.lst_san_pham = data
            else:
                st.session_state.lst_san_pham = []
    except json.JSONDecodeError:
        # Nếu file bị lỗi, tạo lại file rỗng
        st.session_state.lst_san_pham = []
        with open(file_name, "w", encoding="utf-8") as file_json:
            json.dump([], file_json, ensure_ascii=False, indent=4)
else:
    st.session_state.lst_san_pham = []

if not st.session_state.lst_san_pham:
    st.session_state.lst_san_pham = [
        {"Tên sản phẩm": "Áo thun nam cổ tròn", "Số lượng bán": 3200, "Danh mục": "Quần áo", "Giá bán": "250,000 VND", "Tình trạng": "Còn hàng"},
        {"Tên sản phẩm": "Giày sneaker nữ trắng", "Số lượng bán": 2850, "Danh mục": "Giày dép", "Giá bán": "650,000 VND", "Tình trạng": "Còn hàng"},
        {"Tên sản phẩm": "Balo laptop 15 inch", "Số lượng bán": 2100, "Danh mục": "Phụ kiện", "Giá bán": "480,000 VND", "Tình trạng": "Còn hàng"},
        {"Tên sản phẩm": "Tai nghe Bluetooth T5", "Số lượng bán": 1900, "Danh mục": "Điện tử", "Giá bán": "850,000 VND", "Tình trạng": "Còn hàng"},
        {"Tên sản phẩm": "Áo sơ mi caro nữ", "Số lượng bán": 1630, "Danh mục": "Quần áo", "Giá bán": "290,000 VND", "Tình trạng": "Sắp hết hàng"},
    ]

st.set_page_config(layout="wide") # Mở rộng layout full trang

hide_sidebar_style = """
    <style>
        [data-testid="stSidebarNav"] {display: none;}
    </style>
"""
st.markdown(hide_sidebar_style, unsafe_allow_html=True)

st.sidebar.title("Cửa hàng ABC")
st.sidebar.write("MENU CHÍNH")
st.sidebar.page_link("pages/trang_chu.py",label="Trang chủ")
st.sidebar.page_link("pages/them_mat_hang.py",label="Thêm mặt hàng")
st.sidebar.page_link("pages/bao_cao_ban_hang.py",label="Báo cáo bán hàng")
st.sidebar.page_link("pages/doanh_thu_&_loi_nhuan.py",label="Doanh thu & lợi nhuận")
st.sidebar.page_link("pages/nhan_vien_&_khach_hang.py",label="Nhân viên & khách hàng")
st.sidebar.markdown("---", True)
st.sidebar.caption("Đăng nhập Quản lý - Nguyễn Văn A")

st.title("BẢNG ĐIỀU KHIỂN DOANH THU CỬA HÀNG")
st.caption("Theo dõi doanh thu, đơn hàng, khách hàng và sản phẩm bán chạy")

col1,col2,col3,col4 = st.columns(4)
with col1:
    st.header("Doanh thu tháng này")
    st.metric(label="Tổng doanh thu",value="756,000,000 VNĐ",delta="+10%")
    st.button("Xem chi tiết doanh thu")

with col2:
    st.header("Đơn hàng")
    st.metric(label="Số đơn hàng",value="1478",delta="+7%")
    st.button("Xem chi tiết đơn hàng")

with col3:
    st.header("Khách hàng mới")
    st.metric(label="Khách hàng đăng ký mới",value="428",delta="-2%")
    st.button("Xem chi tiết khách hàng")

with col4:
    st.header("Sản phẩm bán chạy")
    st.metric(label="Số sản phẩm bán ra",value="11359",delta="+6%")
    st.button("Xem sản phẩm chi tiết")

st.markdown("---", True)

col5,col6 = st.columns(2)

with col5:
    lst_doanh_thu_ngay = [
        42_000_000,35_000_000,56_000_000,37_000_000,48_000_000,51_000_000,62_000_000,74_000_000,49_000_000,66_000_000
        ]
    st.header("Biểu đồ doanh thu theo ngày")
    st.area_chart(lst_doanh_thu_ngay)

with col6:
    lst_doanh_thu_thang = [419,468,569,610,784,914]
    st.header("Doanh thu 6 tháng gần nhất")
    st.bar_chart(lst_doanh_thu_thang)

st.markdown("---", True)

# Ô tìm kiếm sản phẩm
search = st.text_input("🔍 Tìm sản phẩm:")

# Lọc theo tìm kiếm
if search:
    search_lower = search.lower()
    loc = [
        p for p in st.session_state.lst_san_pham
        if search_lower in p["Tên sản phẩm"].lower() or search_lower in p["Danh mục"].lower()
    ]
else:
    loc = st.session_state.lst_san_pham

# Chỉ lấy top 5 sản phẩm bán chạy nhất
top5 = sorted(loc, key=lambda x: x["Số lượng bán"], reverse=True)[:5]

# Hiển thị bảng sản phẩm
if top5:
    st.table({
        "Tên sản phẩm": [p["Tên sản phẩm"] for p in top5],
        "Số lượng bán": [p["Số lượng bán"] for p in top5],
        "Danh mục": [p["Danh mục"] for p in top5],
        "Giá bán": [p["Giá bán"] for p in top5],
        "Tình trạng": [p["Tình trạng"] for p in top5],
    })
else:
    st.info("📭 Chưa có sản phẩm nào. Hãy thêm mới để bắt đầu!")