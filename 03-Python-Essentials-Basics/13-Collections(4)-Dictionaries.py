# 1. Khởi tạo Dictionary
phong_tro = {
    "ma_phong": "P101",
    "gia_thue": 2500000,
    "trang_thai": "Đang thuê",
    "tien_nghi": ["Máy lạnh", "Wifi", "Giường"] # Dictionary có thể chứa List
}

# 2. Truy xuất dữ liệu (dùng Key để lấy Value)
print("Mã phòng:", phong_tro["ma_phong"])
print("Giá thuê:", phong_tro.get("gia_thue"))

# 3. Thêm mới hoặc Cập nhật giá trị
phong_tro["dien_tich"] = 20        # Thêm key mới
phong_tro["gia_thue"] = 2700000    # Cập nhật giá trị cũ
print("Sau khi cập nhật:", phong_tro)

# 4. Xóa một phần tử
phong_tro.pop("trang_thai")        # Xóa theo key

# 5. Duyệt qua Dictionary
print("\nThông tin chi tiết:")
for key, value in phong_tro.items():
    print(f"{key}: {value}")