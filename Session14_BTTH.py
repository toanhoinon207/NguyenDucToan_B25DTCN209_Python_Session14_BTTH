grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print(f"{'Mã SV':<5} | {'Tên Học Sinh':<19} | {'Điểm Toán':<9} | {'Điểm Anh':<9} | {'ĐTB':<10}")
    print("------------------------------------------------------------")
    for student in book:
        math_score = student['info'][0]
        english_score = student['info'][1]
        avg_score = (math_score + english_score) / 2
        print(f"{student['id']:<5} | {student['name']:<19} | {math_score:<9} | {english_score:<9} | {avg_score:<10}")

def add_student(book):
    while True:
        add_id = input("\nNhập mã học sinh mới: ").strip().upper()
        found = False
        for student in book:
            if student['id'] == add_id:
                found = True
                print(f"Lỗi: Mã học sinh {add_id} đã tồn tại! Vui lòng nhập mã khác.")
                break
        if not found:
            name = input("Nhập tên học sinh: ")
            math_score = float(input("Nhập điểm Toán: "))
            english_score = float(input("Nhập điểm Anh: "))
            book.append({
                "id": add_id,
                "name": name,
                "info": (math_score, english_score)
            })
            print(f"Thành công: Đã thêm học sinh {add_id} vào hệ thống!")
            break

def update_score(book):
    update_id = input("\nNhập mã học sinh cần cập nhật: ").strip().upper()
    found = False
    for index, student in enumerate(book):
        if student['id'] == update_id:
            found = True
            math_score = float(input("Nhập điểm Toán mới: "))
            english_score = float(input("Nhập điểm Anh mới: "))
            book[index]['info'] = (math_score, english_score)
            print(f"Thành công: Đã cập nhật điểm cho học sinh {update_id}!")
            break
    if not found:
        print(f"\nKhông tìm thấy học sinh {update_id}!")

def delete_student(book):
    delete_id = input("\nNhập mã học sinh cần xóa: ").strip().upper()
    found = False
    for student in book:
        if student['id'] == delete_id:
            found = True
            book.remove(student)
            print(f"Thành công: Đã xóa hồ sơ học sinh {delete_id} khỏi hệ thống!")
            break
    if not found:
        print(f"\nKhông tìm thấy học sinh {delete_id}!")

def main():
    while True:
        print("""
=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================""")
        try:
            choice = int(input("Chọn chức năng (1-5): "))
            if choice == 1:
                display_grades(grade_book)
            elif choice == 2:
                add_student(grade_book)
            elif choice == 3:
                update_score(grade_book)
            elif choice == 4:
                delete_student(grade_book)
            elif choice == 5:
                print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

main()
