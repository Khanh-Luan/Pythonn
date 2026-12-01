class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade # Điểm từ 0 - 100

class Course:
    def __init__(self, name, max_students):
        self.name = name
        self.max_students = max_students
        self.students = [] # Danh sách chứa các học sinh

    def add_student(self, student):
        if len(self.students) < self.max_students:
            self.students.append(student)
            return True
        return False

    def get_average_grade(self):
        if len(self.students) == 0:
            return 0
        tong_diem = 0
        for student in self.students:
            tong_diem = tong_diem + student.grade
        return tong_diem / len(self.students)

    # 1. TÍNH NĂNG MỚI: Tìm học sinh điểm cao nhất
    def get_best_student(self):
        if len(self.students) == 0:
            return None
        
        # Giả sử học sinh đầu tiên là giỏi nhất
        hoc_sinh_gioi_nhat = self.students[0]
        
        for student in self.students:
            if student.grade > hoc_sinh_gioi_nhat.grade:
                hoc_sinh_gioi_nhat = student
                
        return hoc_sinh_gioi_nhat

    # 2. TÍNH NĂNG MỚI: Xóa học sinh theo tên
    def remove_student(self, name_to_remove):
        for student in self.students:
            if student.name == name_to_remove:
                self.students.remove(student)
                return True # Xóa thành công
        return False # Không tìm thấy tên

    # 3. TÍNH NĂNG MỚI: Sắp xếp học sinh theo điểm (Cao đến Thấp)
    def sort_students_by_grade(self):
        # Tạo một danh sách bản sao để không làm hỏng thứ tự gốc
        danh_sach_sap_xep = list(self.students)
        
        # Dùng thuật toán sắp xếp nổi bọt (Bubble Sort) đơn giản nhất cho người mới
        n = len(danh_sach_sap_xep)
        for i in range(n):
            for j in range(0, n - i - 1):
                if danh_sach_sap_xep[j].grade < danh_sach_sap_xep[j + 1].grade:
                    # Đổi chỗ 2 học sinh cho nhau
                    tam = danh_sach_sap_xep[j]
                    danh_sach_sap_xep[j] = danh_sach_sap_xep[j + 1]
                    danh_sach_sap_xep[j + 1] = tam
                    
        return danh_sach_sap_xep

# --- MENU CHƯƠNG TRÌNH ---
lop_hoc = Course("Math", 5)

while True:
    print("\n--- MENU QUẢN LÝ LỚP HỌC ---")
    print("1. Thêm học sinh")
    print("2. Xem danh sách lớp")
    print("3. Xem điểm trung bình cả lớp")
    print("4. Tìm học sinh giỏi nhất")
    print("5. Sắp xếp học sinh theo điểm (Cao -> Thấp)")
    print("6. Xóa học sinh khỏi lớp")
    print("7. Thoát")
    
    lua_chon = input("Nhập số bạn chọn (1-7): ")

    if lua_chon == "1":
        print("\n[Thêm học sinh]")
        ten = input("Nhập tên: ")
        tuoi = int(input("Nhập tuổi: "))
        diem = float(input("Nhập điểm: "))
        
        hoc_sinh_moi = Student(ten, tuoi, diem)
        if lop_hoc.add_student(hoc_sinh_moi):
            print("=> Đã thêm thành công!")
        else:
            print("=> Thất bại! Lớp đã đầy chỗ.")

    elif lua_chon == "2":
        print("\n[Danh sách lớp]")
        if len(lop_hoc.students) == 0:
            print("Lớp đang trống.")
        else:
            for hs in lop_hoc.students:
                print("Tên:", hs.name, "| Tuổi:", hs.age, "| Điểm:", hs.grade)

    elif lua_chon == "3":
        print("\n[Điểm trung bình]")
        dtb = lop_hoc.get_average_grade()
        print("=> Điểm trung bình là:", dtb)

    elif lua_chon == "4":
        print("\n[Học sinh giỏi nhất]")
        gioi_nhat = lop_hoc.get_best_student()
        if gioi_nhat == None:
            print("Chưa có học sinh nào trong lớp.")
        else:
            print("=> Xin chúc mừng:", gioi_nhat.name, "với số điểm:", gioi_nhat.grade)

    elif lua_chon == "5":
        print("\n[Bảng xếp hạng theo điểm số]")
        ds_sap_xep = lop_hoc.sort_students_by_grade()
        if len(ds_sap_xep) == 0:
            print("Chưa có học sinh nào.")
        else:
            thu_hang = 1
            for hs in ds_sap_xep:
                print(f"Hạng {thu_hang}: Tên: {hs.name} - Điểm: {hs.grade}")
                thu_hang = thu_hang + 1

    elif lua_chon == "6":
        print("\n[Xóa học sinh]")
        ten_xoa = input("Nhập tên học sinh cần xóa: ")
        if lop_hoc.remove_student(ten_xoa):
            print("=> Đã xóa thành công học sinh:", ten_xoa)
        else:
            print("=> Không tìm thấy học sinh nào tên:", ten_xoa)

    elif lua_chon == "7":
        print("\nTạm biệt bạn!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 7!")
