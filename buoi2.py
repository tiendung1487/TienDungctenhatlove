tuoi = 18
if tuoi >= 18:
    print("m đủ tuổi đi tù rồi")

diem = 45
if diem >= 50:
    print ("đỗ rồi l ơi")
else:
    print ("ngu vl thi lại đi")


tuoi = 20
co_the = True
if tuoi >= 18 and co_the:
    print("OK vào đi")
else:
    print("m cút")

x = 5
if x < 0 or x > 10:
    print("ngoài khoảng")

mon_hoc = ["Toán", "Lý", "Hóa"]
for mon in mon_hoc: 
    print(mon)
for ky_tu in "cailonma":
    print(ky_tu)


for i in range(1,4):
    for j in range(1,4):
        print(f"{i}x{j}={i*j}",end=" ")
    print() 

ket_qua = []
for i in range (1,6):
    if 1 % 2 == 0:
        ket_qua.append(i*i)
print(ket_qua)

dem = 1
while dem <=5:
    print(f"lần {dem}")
    dem += 1

tuoi = int(input("m bao nhiêu tuổi:"))
while tuoi < 0 or tuoi > 102:
    print("M đéo đủ tuổi")
    tuoi = int(input("Khai thật nhanh"))
    print(f"Tuổi:{tuoi}")

bi_mat = 42
doan = 0
while doan != bi_mat:
    doan = int(input("Đoán: "))
    if doan < bi_mat:
        print("Lớn Hơn!")
    elif doan > bi_mat:
        print("Nhỏ hơn!")  
    else:
        print("Chính xác!")


x = 16 
dem = 0 
while x > 1:
    x =x // 2
    dem += 1
print(f"số lần lặp:{dem}")


for i in range (1, 11):
    if i == 5:
        print("Bố m tìm thấy số 5 rồi, Đứng im ")
        break
    print(i)


for i in range(1,11):
    if i % 2 == 0:
        continue
    print(i)

for i in range(5):
    pass
def xu_ly_loi ():
    pass


for i in range(1,8):
    if i == 3:
        continue
    if i == 6:
        break
    print(i)
