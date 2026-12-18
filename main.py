"""Chương trình menu dòng lệnh thẻ thành viên WinMart. Chạy: python main.py"""
from the_thanh_vien import make_members, find_member, register, add_points, redeem, cancel, normalize_phone


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== WINMART - THẺ THÀNH VIÊN =====")
    print("1. Tra điểm")
    print("2. Đăng ký thành viên")
    print("3. Tích điểm theo hóa đơn")
    print("4. Đổi điểm")
    print("5. Hủy thẻ")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    members = make_members()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        if choice == "1":
            text = input("Số điện thoại: ")
            try:
                points = find_member(members, text)
                phone = normalize_phone(text)
                print(f"Thành viên {phone}: {points} điểm")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "2":
            text = input("Số điện thoại: ")
            try:
                phone = register(members, text)
                print(f"Đã đăng ký {phone}, điểm: 0")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            text = input("Số điện thoại: ")
            amount_text = input("Số tiền hóa đơn: ")
            try:
                gained, total = add_points(members, text, amount_text)
                print(f"Cộng {gained} điểm. Tổng: {total} điểm")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            text = input("Số điện thoại: ")
            points_text = input("Số điểm muốn đổi: ")
            try:
                remaining = redeem(members, text, points_text)
                print(f"Đổi điểm thành công. Còn lại: {remaining} điểm")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            text = input("Số điện thoại: ")
            try:
                lost_points = cancel(members, text)
                phone = normalize_phone(text)
                print(f"Đã hủy thẻ {phone} ({lost_points} điểm bị hủy)")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "6":
            print(f"Đang có {len(members)} thành viên. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
