# CÁC THUỘC TÍNH/KHÁI NIỆM OOP:

# 1. Class: Bản thiết kế (blueprint) định nghĩa thuộc tính và hành vi.
# 2. Object: Thực thể cụ thể được tạo ra từ Class.

# 4 TRỤ CỘT CỐT LÕI:
# - Inheritance (Kế thừa): Lớp con kế thừa thuộc tính/phương thức từ lớp cha.
# - Polymorphism (Đa hình): Các đối tượng khác nhau thực thi cùng một phương thức theo cách riêng.
# - Encapsulation (Đóng gói): Che giấu dữ liệu bên trong, hạn chế truy cập trực tiếp (private/protected).
# - Abstraction (Trừu tượng): Ẩn các chi tiết triển khai phức tạp, chỉ show ra các chức năng cần thiết.

#example
class Parrot:
    def __init__(self, name, age, color):
        self.name = name
        self.age = age
        self.color = color


    def sing(self, song):
        return f"{self.name} đang hát bài {song}."

    def dance(self):
        return f"{self.name} đang nhảy múa vui vẻ!"


parrot1 = Parrot("Blu", 2, "Xanh dương")
parrot2 = Parrot("Rio", 5, "Vàng")

# Truy cập thuộc tính
print(f"{parrot1.name} là một chú vẹt {parrot1.color}, năm nay {parrot1.age} tuổi.")

# Gọi hành vi (phương thức)
print(parrot1.sing("Happy Birthday"))
print(parrot2.dance())