ten_sinh_vien = "Đàm Nuận"
so_luong_san_pham = 10
diem_trung_binh = 8.5
is_active = True
MAX_RETRY = 3 #hằng số
#khai báo các biến khác nhau
ten_sinh_vien = "Đàm Nuận"
tuoi = 20
diem = 8.5
la_sinh_vien = True

# gán nhiều biến cùng lúc
x = y = z = 0 

#hoán đổi giá trị không cần biến tạm
a, b = 10, 20
print(a, b) # 10 20
a,b = b, a
print(a, b) #20 10

#kiểm tra dữ liệu 
print(type(tuoi)) #<class 'str'>

#khai báo chuỗi
ten = "Đàm Nuận"
truong = 'Cao Đẳng Việt Mỹ'
mo_ta = """Đây là chuỗi
nhiều dòng"""

#f-string (Python 3.6+) - chuỗi định dạng
tuoi = 20
thong_bao = f"xin chao {ten}, {tuoi} tuổi!"
print(thong_bao)

#các phương tiện hữu ích
print(ten.upper()) #ĐÀM NUẬN
print(ten.lower()) #đàm nuận
print(len(ten)) #13 (độ dài chuỗi)
print (ten.replace("Đàm","Iến"))

#nối chuỗi
ho = "Dam"
ten = "Nuan"
ho_ten = ho + " " + ten

#lặp chuỗi
dau_sao = "*" * 10 #**********

#cắt chuỗi (Slicing)
s = "Python"
print(s[0]) #p
print(s[-1]) #n
print(s[1:4]) #

#kiểm tra chuỗi
print("Py"in "Python") #true
print(s.startswith("Py")) #true
print(s.endswith("on")) #true


#