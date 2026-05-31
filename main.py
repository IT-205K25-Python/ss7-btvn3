# (1) Phân tích và thiết kế giải pháp (Bắt buộc)
#
# Phân tích Input/Output: Xác định rõ dữ liệu đầu vào (kiểu dữ liệu), dữ liệu đầu ra mong đợi.
# Input:
# - Số lượng phiếu đăng kí (int)
# - Họ và tên học viên (string)
# - Tên khóa học (string)
# - Mã học viên (string)
# - Email (string)
# Output (Phiếu đăng kí đã trả ra):
# - Họ tên học viên (Đã chuẩn hóa)
# - Tên khóa học (Đã chuẩn hóa)
# - Mã học viên (Đã chuẩn hóa)
# - Email (Đã chuẩn hóa)
# - Mã xác nhận (Đã chuẩn hóa)

# Đề xuất giải pháp: Cách sử dụng các hàm, phương thức hợp lệ, kiểm tra dữ liệu hợp lệ và các bước thực hiện chương trình.
# Sử dung hàm split để tách từng thành phần trong input, Sử dụng hàm title để chuẩn hóa họ và tên kèm theo tên khóa học, Sử dụng hàm upper cho
# mã học viên và mã xác nhận, Sử dụng hàm lower cho email
# Các phương thức hợp lệ: title(), upper(), lower(), split("|")
# Kiểm tra dữ liệu:
# Kiếm tra số phiếu nhỏ hơn 1, Kiểm tra chuỗi đủ 4 thành phần, kiểm tra email có kí tự @, kiếm tra mã học viên nhỏ hơn 5 kí tự
# Các bước thực hiện:
# Bước 2: Nhập số phiếu
# BƯớc 3: Kiểm tra hợp lệ số phiếu
# Bước 4: Dùng vòng lặp thực hiện cho từng phiếu
# Bước 5: Nhập vào thông tin qua chuỗi
# Bước 6: Sử dụng các hàm để chuẩn hóa
# Bước 7: Kiểm tra hợp lệ thông tin
# Bước 8: In phiếu 

# Thiết kế thuật toán: Viết Pseudocode hoặc mô tả luồng chương trình.
# Luồng:
# - Nhập vào số phiếu
# - Kiểm tra số lượng phiếu < 1 nếu số phiếu nhỏ hơn 0 thì báo lỗi phiếu đăng kí không hợp lệ
# - Dùng vòng lặp để thực hiện với từng phiếu 
# - Nhập chuỗi vào có đủ các thông tin thành phần thông tin: Tên học viên, tên khóa học, mã học viên, mã xác nhận cho từng phiếu
# - Chuẩn hóa dữ liệu lại qua các hàm và phương thức split("|"), title(), upper(), lower()
# - Kiểm tra xem chuỗi thông tin có đủ 5 thành phần hay không nếu không thì báo lỗi dữ liệu đăng ký không hợp lệ bỏ qua phiếu
# - Kiểm tra xem Email có chứa kí tự @ không nếu không thì báo lỗi Email không hợp lệ. Bỏ qua phiếu
# - Kiểm tra xem mã học viên có nhỏ hơn 6 kí tự không nếu có thì báo lỗi Mã học viên không hợp lệ. Bỏ qua phiếu
# - Nếu hợp lệ hết thì in đủ các thông tin phiếu

# (3) Triển khai code
#
# Viết source code Python hoàn chỉnh.
#
# Xử lý các Edge cases đã nêu ở trên.
#
# Code phải sạch sẽ, dễ đọc, sử dụng snake_case cho tên biến và có comment. Chạy mượt mà với cả trường hợp hợp lệ và không hợp lệ.

quantity_register_form = int(input("Nhập số lượng phiếu đăng ký: "))
if(quantity_register_form < 1):
    print("Số lượng phiếu đăng kí không hợp lệ")
else:
    for form in range(1, quantity_register_form + 1):
        user_input = input(f"Nhập phiếu đăng ký thứ {form} theo định dạng (Họ tên học viên | Tên khóa học | Mã học viên | Email): ")
        part_count = 1
        info_parts = user_input.split("|")
        for count in user_input:
            if(count == "|"):
                part_count += 1

        if(part_count != 4):
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu")
            continue
        student_name = info_parts[0].strip().title()
        course_name = info_parts[1].strip().title()
        student_code = info_parts[2].strip().upper()
        email = info_parts[3].strip().lower()

        confirm_code = (student_code + "_" + course_name.replace(" ", "-")).replace(" ", "").upper()
        if(email.find("@") == -1):
            print("Email không hợp lệ. Bỏ qua phiếu")
            continue
        if(len(student_code) < 6):
            print("Mã học viên không hợp lệ. Bỏ qua phiếu")
            continue
        print(len(student_code))
        print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {student_name}")
        print(f"Khóa học: {course_name}")
        print(f"Mã học viên: {student_code}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {confirm_code}")
