import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tạo dữ liệu
data = {
    'Họ tên': ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
    'Chuyên cần': [9.0, 8.0, 7.5, 6.0, 9.5, 8.5, 7.0, 5.0, 8.0, 4.0],
    'Giữa kỳ':    [8.5, 7.0, 6.5, 5.5, 9.0, 7.5, 6.0, 4.5, 8.5, 4.0],
    'Cuối kỳ':    [9.0, 7.5, 7.0, 5.0, 8.5, 8.0, 6.5, 5.0, 9.0, 4.5]
}
df = pd.DataFrame(data)

# 2. Tính điểm tổng kết & Xếp loại
df['Tổng kết'] = (0.2 * df['Chuyên cần'] + 0.3 * df['Giữa kỳ'] + 0.5 * df['Cuối kỳ']).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xếp loại'] = df['Tổng kết'].apply(xep_loai)

# Hiển thị bảng điểm
st.subheader("1. Bảng điểm tổng hợp")
st.dataframe(df, use_container_width=True)

# 3. Thống kê
st.subheader("2. Thống kê lớp học")
diem_tb = df['Tổng kết'].mean()
sv_max = df.loc[df['Tổng kết'].idxmax()]
sv_min = df.loc[df['Tổng kết'].idxmin()]
so_dat = (df['Tổng kết'] >= 5.0).sum()

col1, col2 = st.columns(2)
col1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
col2.metric("Số sinh viên đạt (>= 5.0)", f"{so_dat} / {len(df)}")

st.write(f"- **Sinh viên điểm cao nhất:** {sv_max['Họ tên']} ({sv_max['Tổng kết']} điểm)")
st.write(f"- **Sinh viên điểm thấp nhất:** {sv_min['Họ tên']} ({sv_min['Tổng kết']} điểm)")

# 4. Tra cứu từng sinh viên (Selectbox)
st.subheader("3. Tra cứu điểm sinh viên")
chon_sv = st.selectbox("Chọn sinh viên cần xem:", df['Họ tên'])
info = df[df['Họ tên'] == chon_sv].iloc[0]

st.info(
    f"**Họ tên:** {info['Họ tên']}  \n"
    f"**Chuyên cần:** {info['Chuyên cần']} | **Giữa kỳ:** {info['Giữa kỳ']} | **Cuối kỳ:** {info['Cuối kỳ']}  \n"
    f"**Điểm tổng kết:** {info['Tổng kết']} | **Xếp loại:** {info['Xếp loại']}"
)

# 5. Biểu đồ cột
st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df['Họ tên'], df['Tổng kết'], color='steelblue')
ax.set_title('Điểm tổng kết của 10 sinh viên')
ax.set_xlabel('Tên sinh viên')
ax.set_ylabel('Điểm tổng kết')
ax.set_ylim(0, 10.5)
ax.grid(axis='y', linestyle='--', alpha=0.6)

for i, v in enumerate(df['Tổng kết']):
    ax.text(i, v + 0.2, str(v), ha='center', fontweight='bold')

st.pyplot(fig)

# 6. Thông tin người tạo ở cuối trang (chữ nhỏ)
st.markdown("---")
st.caption("Ứng dụng được tạo bởi: Nguyễn Duy Hiếu - MSSV: 051208011592")
