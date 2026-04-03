import pandas as pd

data = {
    "MaSP": ["SP01", "SP02", "SP03", "SP04", "SP05", "SP06", "SP07", "SP08"],
    "TenSP": ["Chuot", "Ban phim", "Man hinh", "USB", "Laptop", "Loa", "Tai nghe", "Webcam"],
    "LoaiHang": ["Phu kien", "Phu kien", "Thiet bi", "Phu kien", "Thiet bi", "Thiet bi", "Phu kien", "Thiet bi"],
    "DonGia": [150000, 300000, 2500000, 180000, 14500000, 750000, 450000, 900000],
    "SoLuongTon": [25, 18, 7, 40, 5, 12, 20, 8]
}

df = pd.DataFrame(data)
df["GiaTriTonKho"] = df["DonGia"] * df["SoLuongTon"]

print("Danh sách đầy đủ:\n", df, "\n")

print("1. Sản phẩm có Đơn giá > 500000:\n", df[df["DonGia"] > 500000], "\n")

print("2. Sắp xếp theo GiaTriTonKho giảm dần:\n",
      df.sort_values(by="GiaTriTonKho", ascending=False), "\n")

print("3. Sản phẩm có SoLuongTon < 10:\n",
      df[df["SoLuongTon"] < 10])