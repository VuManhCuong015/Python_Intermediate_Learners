# 1. Iterable: Là các đối tượng chứa dữ liệu (list, tuple, str, dict...).
#    - Có thể dùng vòng lặp for trực tiếp.
#    - Dùng iter() để lấy ra một Iterator.
#
# 2. Iterator: Là đối tượng dùng để duyệt qua dữ liệu.
#    - Dùng next() để lấy phần tử kế tiếp.
#    - Dùng __iter__() và __next__() để tạo ra iterator tùy chỉnh.


#ex iterable
# mytuple = ("apple", "banana", "cherry")
# mystr = "banana"
mytuple = ("apple", "banana", "cherry")
for x in mytuple:
    print(x)

#ex Iterator
mytuple = ("apple", "banana", "cherry")
myit = iter(mytuple) # 'myit' chính là Iterator

#lay tung gia tri
print(next(myit)) # Kết quả: apple
print(next(myit)) # Kết quả: banana
print(next(myit)) # Kết quả: cherry