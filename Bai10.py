import pandas as pd

# ==================== TẠO DATAFRAME ====================
data = {
    "MaHD": ["HD01","HD02","HD03","HD04","HD05","HD06","HD07","HD08","HD09","HD10","HD11","HD12"],
    "NhanVien": ["An","Binh","Chi","An","Dung","Chi","An","Binh","Dung","Chi","An","Binh"],
    "SoLuong": [1,5,2,3,1,4,2,6,1,2,1,3],
    "DonGia": [14500000,150000,2500000,750000,900000,450000,300000,180000,2500000,900000,14500000,300000]
}

df = pd.DataFrame(data)

# Tạo cột DoanhThu = SoLuong * DonGia
df["DoanhThu"] = df["SoLuong"] * df["DonGia"]

print("=== Danh sách giao dịch đầy đủ ===\n")
print(df)

# ==================== YÊU CẦU BÀI TẬP ====================

# 1. Tính tổng doanh thu theo từng nhân viên
tong_nv = df.groupby("NhanVien")["DoanhThu"].sum().reset_index()

# 2. Sắp xếp theo doanh thu giảm dần
tong_nv = tong_nv.sort_values(by="DoanhThu", ascending=False)

print("\n=== 1. Tổng doanh thu theo nhân viên ===\n")
print(tong_nv)

# 3. Xác định nhân viên có doanh thu cao nhất
nv_max = tong_nv.iloc[0]

print("\n=== 2. Nhân viên có doanh thu cao nhất ===\n")
print(nv_max)

print(f"\nNhân viên có doanh thu cao nhất là: **{nv_max['NhanVien']}** với {nv_max['DoanhThu']:,.0f} VNĐ")

print("\n=== 3. Nhận xét về kết quả bán hàng ===\n")

for index, row in tong_nv.iterrows():
    nv = row['NhanVien']
    dt = row['DoanhThu']

    if nv == "An":
        print(
            f"- Nhân viên **{nv}**: Doanh thu cao nhất ({dt:,.0f} VNĐ). Đây là nhân viên xuất sắc nhất, chiếm tỷ lệ lớn trong tổng doanh thu.")
    elif nv == "Chi":
        print(f"- Nhân viên **{nv}**: Doanh thu thứ hai ({dt:,.0f} VNĐ). Có hiệu suất tốt, cần tiếp tục duy trì.")
    elif nv == "Dung":
        print(f"- Nhân viên **{nv}**: Doanh thu {dt:,.0f} VNĐ. Cần cải thiện thêm để nâng cao hiệu suất.")
    else:
        print(f"- Nhân viên **{nv}**: Doanh thu {dt:,.0f} VNĐ. Cần có biện pháp hỗ trợ để tăng doanh số.")