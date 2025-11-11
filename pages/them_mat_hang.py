import streamlit as st
import json
import os

file_name = "du_lieu_san_pham.json"

# Mở rộng layout full trang
st.set_page_config(layout="wide") 
# Ẩn sidebar
hide_sidebar_style = """
    <style>
        [data-testid="stSidebarNav"] {display: none;}
    </style>
"""
st.markdown(hide_sidebar_style, unsafe_allow_html=True)

# tạo page_link
st.sidebar.title("Cửa hàng ABC")
st.sidebar.write("MENU CHÍNH")
st.sidebar.page_link("pages/trang_chu.py",label="Trang chủ")
st.sidebar.page_link("pages/them_mat_hang.py",label="Thêm mặt hàng")
st.sidebar.page_link("pages/bao_cao_ban_hang.py",label="Báo cáo bán hàng")
st.sidebar.page_link("pages/doanh_thu_&_loi_nhuan.py",label="Doanh thu & lợi nhuận")
st.sidebar.page_link("pages/nhan_vien_&_khach_hang.py",label="Nhân viên & khách hàng")
st.sidebar.markdown("---", True)
st.sidebar.caption("Đăng nhập Quản lý - Nguyễn Văn A")
# Nhập dữ liệu sản phẩm
st.header("TOP 5 SẢN PHẨM BÁN CHẠY NHẤT")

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

with st.expander("Thêm mặt hàng mới",expanded=True):
    ten = st.text_input("Tên sản phẩm mới")
    so_luong = st.number_input("Số lượng bán",min_value=0,value=0)
    danh_muc = st.selectbox("Danh mục",["Quần áo","Giày dép","Phụ kiện","Điện tử","Khác"], index=0)
    gia_ban = st.text_input("Giá bán (VD:250,000 VNĐ)")
    tinh_trang = st.selectbox("Tình trạng",["Còn hàng","Sắp hết hàng","Hết hàng"],index=0)

    if st.button("Thêm mặt hàng"):
        if ten and gia_ban:
            du_lieu = {
                "Tên sản phẩm": ten,
                "Số lượng bán": so_luong,
                "Danh mục": danh_muc,
                "Giá bán": gia_ban,
                "Tình trạng": tinh_trang
            }
            st.session_state.lst_san_pham.append(du_lieu)
            file_name = "du_lieu_san_pham.json"
            with open(file_name, "w", encoding="utf-8") as file_json:
                json.dump(st.session_state.lst_san_pham, file_json, ensure_ascii=False, indent=4)
            st.success(f"Đã thêm sản phẩm: {ten}")
        else:
            st.warning("Vui lòng nhập đầy đủ Tên và Giá bán.")

st.markdown("---",True)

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




