order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]
while True: 
    print("\n===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Gán tài xế cho đơn hàng")
    print("3. Cập nhật trạng thái giao hàng")
    print("4. Hủy đơn hàng")
    print("5. Thoát chương trình")
    try:
        choose = int(input("Mời bạn chọn chức năng: "))
    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
    if choose == 1:
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for i, order in enumerate(order_list, 1):
                print(f"{i}. {order}")
    elif choose == 2:
        code = input("Nhập mã đơn hàng cần gán tài xế: ").strip().upper()
        found = False
        for i in range(len(order_list)):
            order_code, status = order_list[i].split(" - ")
            if order_code == code:
                found = True
                if status == "PENDING":
                    order_list[i] = f"{order_code} - ASSIGNED"
                    print(f"Đã gán tài xế cho đơn hàng {order_code}.")
                else:
                    print("Chỉ có thể gán tài xế cho đơn hàng đang chờ xử lý.")
                break
        if not found:
            print("Không tìm thấy mã đơn hàng.")
    elif choose == 3:
        code = input("Nhập mã đơn hàng cần cập nhật trạng thái: ").strip().upper()
        found = False
        for i in range(len(order_list)):
            order_code, status = order_list[i].split(" - ")
            if order_code == code:
                found = True
                if status == "ASSIGNED":
                    order_list[i] = f"{order_code} - DELIVERING"
                    print(f"Đơn hàng {order_code} đã chuyển sang trạng thái DELIVERING.")
                elif status == "DELIVERING":
                    order_list[i] = f"{order_code} - COMPLETED"
                    print(f"Đơn hàng {order_code} đã hoàn tất.")
                elif status == "PENDING":
                    print("Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng.")
                elif status == "COMPLETED":
                    print("Đơn hàng đã hoàn tất, không thể cập nhật tiếp.")
                elif status == "CANCELLED":
                    print("Đơn hàng đã bị hủy, không thể cập nhật.")
                break
        if not found:
            print("Không tìm thấy mã đơn hàng.")
    elif choose == 4:
        code = input("Nhập mã đơn hàng cần hủy: ").strip().upper()
        found = False
        for i in range(len(order_list)):
            order_code, status = order_list[i].split(" - ")
            if order_code == code:
                found = True
                if status in ["PENDING", "ASSIGNED"]:
                    order_list[i] = f"{order_code} - CANCELLED"
                    print(f"Đơn hàng {order_code} đã được hủy.")
                elif status == "DELIVERING":
                    print("Đơn hàng đang được giao, không thể hủy.")
                elif status == "COMPLETED":
                    print("Đơn hàng đã hoàn tất, không thể hủy.")
                elif status == "CANCELLED":
                    print("Đơn hàng đã được hủy trước đó.")
                break
        if not found:
            print("Không tìm thấy mã đơn hàng.")
    elif choose == 5:
        print("Thoát chương trình...")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
