#bài 1 
ho_ten = input("Họ Và Tên đầy đủ của m là cdj?:")
print("chào m nha," + ho_ten)

#bài 2
a = float(input("cho t con số thứ nhất:"))
b = float(input("cho t con số thứ hai:"))
tong = a + b
hieu = a - b
tich = a * b
if b != 0:
    thuong = a / b
else:
    thuong = "Đéo chia được cho 0"
    
print("Dấu Cộng KẾT QUẢ =", tong)
print("Dấu Trừ KẾT QUẢ =", hieu)
print("Dấu Sao KẾT QUẢ =", tich)
print("Dấu Chéo KẾT QUẢ =", thuong)

#bài 3
a = float(input("Nhập a: "))
b = float(input("Nhập b: "))

if a == 0:
    if b == 0:
        print("Phương trình vô số nghiệm")
    else:
        print("Phương trình vô nghiệm")
else:
    x = -b / a
    print("Nghiệm của phương trình là x =", x)

#bài 4
a = float(input("Nhập vào số a: "))
b = float(input("Nhập vào số b: "))
c = float(input("Nhập vào số c: "))
if a == 0:
    if b == 0:
        if c == 0:
            print("Phương trình vô số nghiệm")
        else:
            print("Phương trình vô nghiệm")
    else:
        x = -c / b
        print("Nghiệm của phương trình là:", x)
else:
    delta = b**2 - 4*a*c
    if delta < 0:
        print("Phương trình vô nghiệm")
    elif delta == 0:
        x = -b / (2*a)
        print("Phương trình có nghiệm kép:", x)
    else:
        x1 = (-b + delta**0.5) / (2*a)
        x2 = (-b - delta**0.5) / (2*a)
        print("Phương trình có hai nghiệm phân biệt:", x1, "và", x2)

#bài 5
n = int(input("Nhập một số: "))
for i in range(1, n + 1):
    print(i)

#bài 6
n = int(input("Nhập một số: "))
for i in range(1, n + 1):
    if i % 2 == 0:
        print(i)

#bài 7
n = int(input("Nhập một số: "))
for i in range(1, n + 1, 3):
    print(i)

#bài 8
n = int(input("Nhập một số: "))
print("Các số nguyên tố từ 1 đến", n, "là:")
for i in range(2, n + 1):
    la_so_nguyen_to = True

    for j in range(2, i):
        if i % j == 0:
            la_so_nguyen_to = False
            break
    if la_so_nguyen_to:
        print(i)

# bài tập: lọc và bình phương số chẵn
numbers = [1,2,3,4,5,6,7,8,9,10]
ket_qua = []
for i in numbers:
    if i % 2 == 0:
        ket_qua.append(i ** 2)
print("Danh sách mới là:", ket_qua)

# bài tập: quản lí danh sách học sinh 
# Danh sách học sinh ban đầu
hoc_sinh = []

while True:
    print("\n===== QUẢN LÍ HỌC SINH =====")
    print("1. Thêm học sinh")
    print("2. Chèn học sinh vào vị trí bất kì")
    print("3. Xóa học sinh theo tên")
    print("4. Sắp xếp danh sách A-Z")
    print("5. Hiển thị danh sách")
    print("0. Thoát")

    lua_chon = int(input("Nhập lựa chọn: "))

    # 1. Thêm học sinh
    if lua_chon == 1:
        ten = input("Nhập tên học sinh: ")
        hoc_sinh.append(ten)
        print("Đã thêm học sinh!")

    # 2. Chèn học sinh vào vị trí bất kì
    elif lua_chon == 2:
        ten = input("Nhập tên học sinh: ")
        vi_tri = int(input("Nhập vị trí index: "))
        hoc_sinh.insert(vi_tri, ten)
        print("Đã chèn học sinh!")

    # 3. Xóa học sinh theo tên
    elif lua_chon == 3:
        ten = input("Nhập tên học sinh cần xóa: ")

        if ten in hoc_sinh:
            hoc_sinh.remove(ten)
            print("Đã xóa học sinh!")
        else:
            print("Không tìm thấy học sinh!")

    # 4. Sắp xếp A-Z
    elif lua_chon == 4:
        hoc_sinh.sort()
        print("Đã sắp xếp danh sách!")

    # 5. Hiển thị danh sách
    elif lua_chon == 5:
        print("Danh sách học sinh:")
        for hs in hoc_sinh:
            print("-", hs)

    # 0. Thoát
    elif lua_chon == 0:
        print("Thoát chương trình!")
        break

    else:
        print("Lựa chọn không hợp lệ!")