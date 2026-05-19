print("===== HỆ THỐNG QUẢN LÝ CHẤM CÔNG =====")

while True:

    while True:

        total_employee = int(
            input("Nhập số lượng nhân viên: ")
        )

        if total_employee <= 0:
            print("Lỗi")
        else:
            break

    for employee_number in range(1, total_employee + 1):

        print("\n--- Nhân viên", employee_number, "---")

        while True:

            employee_name = input("Nhập tên nhân viên: " ).strip()

            if employee_name == "":
                print("không được để trống!")
            else:
                break

        while True:

            working_days = int(
                input("Nhập số ngày đi làm: ")
            )

            if working_days < 0:
                print("Lỗi ")
            else:
                break

        print("\n===== THÔNG TIN NHÂN VIÊN =====")
        print("Tên nhân viên:", employee_name)
        print("Số ngày đi làm:", working_days)

        if working_days < 20:
            print("Đánh giá: Cần cải thiện chuyên cần")
        else:
            print("Đánh giá: Nhân viên chuyên cần tốt")

    choice = input(
        "\nBạn có muốn tiếp tục không? (y/n): ").strip().lower()

    if choice == "n":
        print("\nChương trình kết thúc. Tạm biệt!")
        break