# Create - tạo
my_list = [1, "hello", 3.14]

# Read - đọc
print(my_list[0])  # output:1

# Update - cập nhật
my_list[1] = "world"

# Delete - xóa
my_list.remove("world")
my_list.pop(0)  # xóa cuối

# append() - thêm vào cuối danh sách
fruits = ["apple", "banana"]
fruits.append("cherry")

# insert() - thêm vào vị trí chỉ định
fruits: ["apple", "banana", "cherry"]
fruits.insert(1, "mango")

#remove() - theo giá trị
nums = [10, 20, 30, 40]
nums.remove(20)
#kết quả:
[10,30,40]

#pop() - theo chỉ số
last = nums.pop()
#xóa cuối -> 20
firts = nums.pop()
#xóa đầu -> 10

#kĩ thuật slicing - cắt lát list
#sữ liệu mẫu
data = [0 , 10, 20, 30, 40, 50]
#kĩ thuật đảo nhược danh sách cực nhanh
data[::-1] # -> [50, 40, 30, 20, 10, 0]
#[1:3]: lấy trị trí từ 1-3
data[1:3]
#[:2] lấy từ đầu đến trước 2
data[:2]
#[::2] lấy cách quãng 2 đvi
data[::2]

#TUPLE

#tuple 
#tọa độ không gian
cordinates = (10.0, 20.5)
#định nghĩa màu sắc
rgb_color = (255, 128, 0)
#tuple có 1 phần tử 
single_item = (42,)
#** dấu , là bắt buộc để Python nhận diện ra tuple


#Dictionnary

# khởi tạo Dictionary
student = {"name": "Luận", "age": 20, "major": "Computer Science", "gpa": 8.5}
#thêm/cập nhật
student["email"] = "alice@uni.edu" #thêm mới
#xóa phần tử
del student["major"]
removed = student.pop("email")
#truy cập an toàn
print(student["name"]) #alice
print(student.get("gpa", 0.0)) #tránh KeyError
#duyệt Dictionary
for key, value in student.items():
    print(f"{key}:{value}")

#hồ sơ người dùng
user = {
    "id": 123,
    "username": "john_doe",
    "email": "john@example.com",
    "is_active": True
}

# cấu hình ứng dụng
config = {
    "theme": "dark",
    "font_size": 14,
    "language": "vi",
    "notifications": True
}

# đếm tần suất từ
# xử lý chuỗi văn bản thành dictionary
text = "python python java python"
freq = {}
for word in text.split():
    freq[word] = freq.get(word, 0) + 1

#set - tập hợp không có thứ tự và không chứa phần tử trùng lặp 
#khởi tạo và tự loại bỏ trung 
nums = {1, 2, 3, 2, 1}
print(nums) #{1, 2, 3}
#cách tạo set rỗng đúng
empty = set()
not_set = {} #sai! (dict)

#THÊM, XÓA PHẦN TỬ
fruits = {"apple", "banana"}
fruits.add("cherry") #thêm
fruits.discard("mango") #xóa (không lỗi)
fruits.remove("apple") #xóa (lỗi nếu không có)

#LOẠI BỎ TRÙNG LẶP TỪ LIST
data = [1, 2, 3, 3, 3, 3, 4]
unique = list(set(data)) #[1, 2, 3, 4]

# ví dụ minh họa
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

# hợp (Union)
A | B  # {1, 2, 3, 4, 5, 6}

# giao (Intersection)
A & B  # {3, 4}

# hiệu (Difference)
A - B  # {1, 2}
B - A  # {5, 6}

# hiệu đối xứng
A ^ B  # {1, 2, 5, 6}