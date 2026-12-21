import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# Tiêu đề chính
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tạo dữ liệu DataFrame
data = {
    "Họ và tên": ["Nguyễn Văn An", "Trần Thị Bình", "Lâm Thùy Chi", "Hà Văn Dũng", "Trần Lê Minh", "Nguyễn Tuyết Lan", "Trần Ngọc Mi Mi", "Đỗ Văn Nam", "Nguyễn Hoài Phúc", "Lê Ngọc Mai Trang"],
    "Chuyên cần": [8.0, 9.0, 7.0, 9.5, 7.5, 6.0, 9.0, 7.0, 8.0, 9.5],
    "Giữa kỳ": [7.5, 8.0, 6.0, 9.0, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    "Cuối kỳ": [8.0, 8.5, 7.0, 9.0, 7.5, 6.0, 8.5, 7.5, 7.5, 9.5]
}
df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df["Tổng kết"] = (0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]).round(2)

# 3. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# Hiển thị bảng điểm
st.subheader("1. Bảng điểm 10 sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

# 4. Thống kê lớp (Sửa lại cho không bị cắt tên)
st.subheader("📊 Thống kê lớp")
diem_tb = df["Tổng kết"].mean()
sv_cao_nhat = df.loc[df["Tổng kết"].idxmax()]
sv_thap_nhat = df.loc[df["Tổng kết"].idxmin()]
so_sv_dat = (df["Tổng kết"] >= 5.0).sum()

col1, col2 = st.columns(2)
col1.metric("Điểm trung bình của lớp", f"{diem_tb:.2f}")
col2.metric("Số sinh viên đạt (>= 5)", f"{so_sv_dat}/10")

st.success(f"🏆 **Cao nhất:** {sv_cao_nhat['Họ và tên']} – {sv_cao_nhat['Tổng kết']:.2f}")
st.error(f"⬇️ **Thấp nhất:** {sv_thap_nhat['Họ và tên']} – {sv_thap_nhat['Tổng kết']:.2f}")

# 5. Tra cứu sinh viên (Tách 2 hàng metric cho đẹp)
st.subheader("🔍 Tra cứu sinh viên")
ten_sv = st.selectbox("Chọn sinh viên:", df["Họ và tên"])
sv = df[df["Họ và tên"] == ten_sv].iloc[0]

c1, c2, c3 = st.columns(3)
c1.metric("Chuyên cần", f"{sv['Chuyên cần']:.1f}")
c2.metric("Giữa kỳ", f"{sv['Giữa kỳ']:.1f}")
c3.metric("Cuối kỳ", f"{sv['Cuối kỳ']:.1f}")

c4, c5 = st.columns(2)
c4.metric("Điểm tổng kết", f"{sv['Tổng kết']:.2f}")
c5.metric("Xếp loại", sv["Xếp loại"])

# 6. Biểu đồ điểm tổng kết
st.subheader("📈 Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df["Họ và tên"], df["Tổng kết"], color="#5B9BD5")
ax.invert_yaxis()
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên", fontsize=14, fontweight="bold")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.5)
plt.tight_layout()
st.pyplot(fig)

# 7. Thông tin người tạo ứng dụng (chữ nhỏ ở cuối trang)
st.markdown("---")
st.caption("Người thực hiện: Cao Huỳnh Thảo Ngân | MSSV: 051308002194")
