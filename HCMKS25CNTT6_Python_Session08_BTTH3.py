# . Phân tích và thiết kế giải pháp
# Input

# Tên người gửi	kiểu (str)
# SĐT người gửi	kiểu (str)
# Địa chỉ lấy hàng	kiểu (str)
# Tên người nhận kiểu (str)
# SĐT người nhận kiểu (str)
# Địa chỉ giao hàng	 kiểu (str)
# Ghi chú giao hàng	kiểu (str)
# Mã đơn hàng kiểu (str)
# Từ khóa tìm kiếm kiểu	(str)
# Từ khóa thay thế kiểu	(str)
# Lựa chọn menu kiểu (int)


# Output

# Chức năng 1

# Tên người gửi chuẩn hóa
# Tên người nhận chuẩn hóa
# Địa chỉ lấy hàng chuẩn hóa
# Địa chỉ giao hàng chuẩn hóa
# Ghi chú chuẩn hóa
# Độ dài ghi chú
# Số lượng từ trong ghi chú
# Ghi chú chữ thường
# Ghi chú chữ hoa


# Chức năng 2
# Mã đơn hàng ban đầu
# Mã đơn hàng sau chuẩn hóa


# Chức năng 3
# SĐT người gửi đã ẩn
# SĐT người nhận đã ẩn


# Chức năng 4
# Số lần xuất hiện từ khóa
# Ghi chú sau khi thay thế


# Giải pháp
# Sử dụng các hàm xử lý chuỗi:

# strip()	Xóa khoảng trắng đầu cuối
# title()	Viết hoa chữ cái đầu
# upper()	Chuyển thành chữ hoa
# lower()	Chuyển thành chữ thường
# split()	Tách từ
# join()	Chuẩn hóa khoảng trắng
# replace()	Thay thế từ khóa
# count()	Đếm số lần xuất hiện
# startswith()	Kiểm tra tiền tố
# isdigit()	Kiểm tra số điện thoại



# Pseudocode
# Lặp vô hạn
#     Hiển thị menu
#     Nhập lựa chọn
#     Nếu lựa chọn không phải số
#         Báo lỗi
#         Quay lại menu

#     CASE 1:
#         Nhập thông tin đơn hàng
#         Kiểm tra dữ liệu rỗng
#         Hiển thị báo cáo

#     CASE 2:
#         Nhập mã đơn hàng
#         Chuẩn hóa mã
#         Hiển thị kết quả

#     CASE 3:
#         Kiểm tra SĐT người gửi
#         Kiểm tra SĐT người nhận
#         Nếu hợp lệ
#             Ẩn số điện thoại
#             Hiển thị

#     CASE 4:
#         Nếu chưa có ghi chú
#             Thông báo lỗi
#         Nhập từ khóa tìm
#         Nhập từ khóa thay thế
#         Nếu tìm thấy
#             Đếm số lần xuất hiện
#             Thay thế
#             Hiển thị kết quả
#         Ngược lại
#             Thông báo không tìm thấy

#     CASE 5:
#         Thoát

#     CASE KHÁC:
#         Báo lỗi



# Python code

while True:

    print("\n+================================================+")
    print("| HỆ THỐNG QUẢN LÝ ĐƠN GIAO HÀNG GRAB EXPRESS   |")
    print("+================================================+")
    print("| 1. Nhập đơn hàng và xem báo cáo               |")
    print("| 2. Chuẩn hóa mã đơn hàng                      |")
    print("| 3. Ẩn số điện thoại khách hàng                |")
    print("| 4. Tìm kiếm và thay thế từ khóa               |")
    print("| 5. Thoát                                      |")
    print("+================================================+")

    choice = input("Chọn chức năng (1-5): ")

    match choice:
        case 1:

            sender_name = input("Tên người gửi: ")
            sender_phone = input("SĐT người gửi: ")
            pickup_address = input("Địa chỉ lấy hàng: ")

            receiver_name = input("Tên người nhận: ")
            receiver_phone = input("SĐT người nhận: ")
            delivery_address = input("Địa chỉ giao hàng: ")

            delivery_note = input("Ghi chú giao hàng: ")

            if sender_name.strip() == "":
                print("Tên người gửi không được bỏ trống")

            elif sender_phone.strip() == "":
                print("SĐT người gửi không được bỏ trống")
            elif pickup_address.strip() == "":
                print("Địa chỉ lấy hàng không được bỏ trống")
            elif receiver_name.strip() == "":
                print("Tên người nhận không được bỏ trống")
            elif receiver_phone.strip() == "":
                print("SĐT người nhận không được bỏ trống")
            elif delivery_address.strip() == "":
                print("Địa chỉ giao hàng không được bỏ trống")
            elif delivery_note.strip() == "":
                print("Ghi chú giao hàng không được bỏ trống")
            else:
                print(f"Tên người gửi: {sender_name.strip().title()}")
                print(f"Tên người nhận: {receiver_name.strip().title()}")
                print(f"Địa chỉ lấy hàng: "f"{' '.join(pickup_address.split())}")
                print(f"Địa chỉ giao hàng: "f"{' '.join(delivery_address.split())}")
                print(f"Ghi chú giao hàng: {delivery_note.strip()}")
                print(f"Độ dài ghi chú: "f"{len(delivery_note.strip())}")
                count_word = len(delivery_note.strip().split())
                print(f"Số lượng từ trong ghi chú: "f"{count_word}")
                print(f"Ghi chú chữ thường: "f"{delivery_note.lower()}")
                print(f"Ghi chú chữ hoa: "f"{delivery_note.upper()}")


        case 2:
            order_code = input("Nhập mã đơn hàng: ")
            print(f"Mã đơn hàng ban đầu: {order_code}")
            order_code = order_code.strip().upper()
            order_code = "-".join(order_code.split())
            if not order_code.startswith("GRAB-"):
                order_code = "GRAB-" + order_code
            print(f"Mã đơn hàng sau khi chuẩn hóa: "f"{order_code}")


        case 3:

            if sender_phone == "":
                print("Số điện thoại người gửi không được rỗng")
            elif receiver_phone == "":
                print("Số điện thoại người nhận không được rỗng")
            elif not sender_phone.isdigit():
                print("Số điện thoại người gửi không hợp lệ")
            elif not receiver_phone.isdigit():
                print("Số điện thoại người nhận không hợp lệ")
            elif len(sender_phone) != 10:
                print("Số điện thoại người gửi không hợp lệ: ")
                print("Số điện thoại phải có đúng 10 ký tự")
            elif len(receiver_phone) != 10:
                print("Số điện thoại người nhận không hợp lệ: ")
                print("Số điện thoại phải có đúng 10 ký tự")
            else:
                sender_phone_hide = (sender_phone[:3]+ "*****"+ sender_phone[-2:])
                receiver_phone_hide = (receiver_phone[:3]+ "*****"+ receiver_phone[-2:])
                print(f"SĐT người gửi: "f"{sender_phone_hide}")
                print(f"SĐT người nhận: "f"{receiver_phone_hide}")

  
        case 4:

            if delivery_note == "":
                print("Chưa có ghi chú giao hàng để tìm kiếm")
            else:
                find_word = input("Nhập từ khóa cần tìm: ")
                replace_word = input("Nhập từ khóa thay thế: ")
                count_word = delivery_note.count(find_word)
                if count_word > 0:
                    delivery_note = delivery_note.replace(find_word,replace_word)
                    print(f"Số lần xuất hiện của từ khóa: "f"{count_word}")
                    print("Ghi chú giao hàng sau khi thay thế:")
                    print(delivery_note)
                else:
                    print("Không tìm thấy từ khóa trong ghi chú giao hàng")
        
        case 5:
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ!")
