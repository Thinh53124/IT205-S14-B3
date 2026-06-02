students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]


def validate_score(message):
    while True:
        try:
            score = float(input(message))
            if 0 <= score <= 10:
                return score
            print("Điểm phải nằm trong khoảng từ 0 đến 10!")
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")


def find_student_by_id(student_list, student_id):
    for index, student in enumerate(student_list):
        if student["student_id"] == student_id:
            return index
    return -1


def print_student_list(student_list):
    print("\n===== DANH SÁCH HỌC VIÊN =====")

    for index, student in enumerate(student_list, start=1):
        print(
            f"{index:<3} "
            f"Mã: {student['student_id']:<6} | "
            f"Tên: {student['name']:<20} | "
            f"Toán: {student['math_score']:<4} | "
            f"Anh: {student['english_score']:<4}"
        )


def add_new_student(student_list):
    new_student_id = input("Nhập mã học viên mới: ")

    if find_student_by_id(student_list, new_student_id) != -1:
        print("Mã học viên đã tồn tại!")
        return

    new_student_name = input("Nhập tên học viên mới: ")

    new_student_math_score = validate_score(
        "Nhập điểm Toán học viên mới: "
    )

    new_student_english_score = validate_score(
        "Nhập điểm Anh học viên mới: "
    )

    new_student = {
        "student_id": new_student_id,
        "name": new_student_name,
        "math_score": new_student_math_score,
        "english_score": new_student_english_score
    }

    student_list.append(new_student)
    print("Đã thêm học viên mới thành công!")


def update_score(student_list):
    student_id = input("Nhập mã học viên cần cập nhật: ")

    index = find_student_by_id(student_list, student_id)

    if index == -1:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return

    print("Nhập điểm mới cho học viên:")

    student_list[index]["math_score"] = validate_score(
        "Nhập điểm Toán mới: "
    )

    student_list[index]["english_score"] = validate_score(
        "Nhập điểm Anh mới: "
    )

    print("Cập nhật điểm thành công!")


def get_rank(average_score):
    if average_score >= 8:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5:
        return "Trung bình"
    else:
        return "Yếu"


def evaluate_students(student_list):
    print("\n===== DANH SÁCH ĐÁNH GIÁ HỌC LỰC =====")

    for student in student_list:
        average_score = (
            student["math_score"] +
            student["english_score"]
        ) / 2

        rank = get_rank(average_score)

        print(
            f"Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"ĐTB: {average_score:.2f} | "
            f"Xếp loại: {rank}"
        )


while True:
    print("""
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====
1. Hiển thị danh sách học viên
2. Thêm học viên mới
3. Cập nhật điểm thi theo mã học viên
4. Đánh giá học lực của toàn bộ học viên
5. Thoát chương trình
""")

    choose = input("Vui lòng nhập chức năng (1-5): ")

    match choose:
        case "1":
            print_student_list(students)

        case "2":
            add_new_student(students)

        case "3":
            update_score(students)

        case "4":
            evaluate_students(students)

        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")