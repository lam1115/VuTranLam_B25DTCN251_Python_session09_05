order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING",
]

while True:
    choice = int(input("""
===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Gán tài xế cho đơn hàng
3. Cập nhật trạng thái giao hàng
4. Hủy đơn hàng
5. Thoát chương trình

Mời nhập lựa chọn: 
"""))

    match choice:
        case 1:
            if order_list == []:
                print("Danh sách đơn hàng hiện đang trống.\n")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for i, order in enumerate(order_list, start=1):
                    print(f"{i}. {order}")
                print()

        case 2:
            order_code = input("Nhập mã đơn hàng cần gán tài xế: ")
            order_code = order_code.strip().upper()

            found = False
            for i, order in enumerate(order_list):
                code = order.split(" - ")[0]
                status = order.split(" - ")[1]

                if code == order_code:
                    found = True
                    if status == "PENDING":
                        order_list[i] = code + " - ASSIGNED"
                        print("Gán tài xế thành công.\n")
                    else:
                        print("Chỉ có thể gán tài xế cho đơn hàng đang chờ xử lý.\n")
            if found == False:
                print("Không tìm thấy mã đơn hàng.\n")

        case 3:
            order_code = input("Nhập mã đơn hàng cần cập nhật: ")
            order_code = order_code.strip().upper()

            found = False
            for i, order in enumerate(order_list):
                code = order.split(" - ")[0]
                status = order.split(" - ")[1]

                if code == order_code:
                    found = True
                    if status == "ASSIGNED":
                        order_list[i] = code + " - DELIVERING"
                        print("Cập nhật trạng thái thành DELIVERING.\n")
                    elif status == "DELIVERING":
                        order_list[i] = code + " - COMPLETED"
                        print("Cập nhật trạng thái thành COMPLETED.\n")
                    elif status == "PENDING":
                        print(
                            "Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng.\n"
                        )
                    elif status == "COMPLETED":
                        print("Đơn hàng đã hoàn tất, không thể cập nhật tiếp.\n")
                    elif status == "CANCELLED":
                        print("Đơn hàng đã bị hủy, không thể cập nhật.\n")

            if found == False:
                print("Không tìm thấy mã đơn hàng.\n")

        case 4:
            order_code = input("Nhập mã đơn hàng cần hủy: ")
            order_code = order_code.strip().upper()
            found = False

            for i, order in enumerate(order_list):
                code = order.split(" - ")[0]
                status = order.split(" - ")[1]
                if code == order_code:
                    found = True
                    if status == "PENDING" or status == "ASSIGNED":
                        order_list[i] = code + " - CANCELLED"
                        print("Hủy đơn hàng thành công.\n")
                    elif status == "DELIVERING":
                        print("Đơn hàng đang được giao, không thể hủy.\n")
                    elif status == "COMPLETED":
                        print("Đơn hàng đã hoàn tất, không thể hủy.\n")
                    elif status == "CANCELLED":
                        print("Đơn hàng đã được hủy trước đó.\n")
            if found == False:
                print("Không tìm thấy mã đơn hàng.\n")

        case 5:
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!\n")
