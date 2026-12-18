# Phân tích và thiết kế: thẻ thành viên WinMart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Tra điểm | Chọn `1`, số điện thoại (`str`) | `Thành viên <số chuẩn>: <điểm> điểm` | Sai dạng SĐT: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`; không tồn tại (hoặc đã hủy): `Lỗi: Không có thành viên <số>` |
| 2. Đăng ký thành viên | Chọn `2`, số điện thoại (`str`) | `Đã đăng ký <số chuẩn>, điểm: 0` | Sai dạng SĐT: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`; đã có (kể cả gõ có dấu cách/chấm): `Lỗi: Số điện thoại đã là thành viên` |
| 3. Tích điểm theo hóa đơn | Chọn `3`, SĐT (`str`), số tiền (`str`) | `Cộng <điểm> điểm. Tổng: <tổng> điểm` (`điểm = tiền // 1000`) | SĐT sai/không có; tiền < 1000, âm, thập phân, chữ: `Lỗi: Số tiền phải là số nguyên từ 1000 trở lên` |
| 4. Đổi điểm | Chọn `4`, SĐT (`str`), số điểm đổi (`str`) | `Đổi điểm thành công. Còn lại: <điểm> điểm` | SĐT sai/không có; điểm $\le 0$ hoặc không nguyên: `Lỗi: Số điểm đổi phải là số nguyên dương`; đổi quá số đang có: `Lỗi: Không đủ điểm (hiện có <điểm>)` |
| 5. Hủy thẻ | Chọn `5`, số điện thoại (`str`) | `Đã hủy thẻ <số chuẩn> (<điểm> điểm bị hủy)` | SĐT sai/không có (hoặc đã hủy trước đó): `Lỗi: Không có thành viên <số>` |
| 6. Thoát | Chọn `6` (`str`) | `Đang có <n> thành viên. Tạm biệt!` và dừng | Nhập lựa chọn ngoài `1..6`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo `members = make_members()` (4 thành viên mẫu).
2. Lặp vô hạn:
   - In menu `show_menu()`, đọc `choice = input("Chọn chức năng (1-6): ").strip()`.
   - Với các chức năng `1..5`, đọc thông tin từ bàn phím rồi gọi hàm nghiệp vụ tương ứng (`find_member`, `register`, `add_points`, `redeem`, `cancel`) trong khối `try...except ValueError`:
     - Mỗi hàm nghiệp vụ chuẩn hóa số điện thoại qua `normalize_phone(text)`, kiểm tra hợp lệ bằng `check_phone(phone)` (10 chữ số, bắt đầu bằng `0`).
     - Tra cứu/cập nhật trực tiếp trên `dict` `members` theo khóa `phone`.
     - Nếu có `ValueError`, bắt lỗi và in `Lỗi: <thông báo>`, không làm thay đổi dữ liệu và không dừng chương trình.
   - Nếu `choice == "6"`: in `Đang có {len(members)} thành viên. Tạm biệt!` và `break`.
   - Lựa chọn khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.`.

## 3. Dict hay list

- **Độ phức tạp mỗi lần tra theo số điện thoại:**
  - **`dict`:** **$O(1)$ trung bình** (tính hàm băm của chuỗi số điện thoại và truy cập thẳng vào ô tương ứng).
  - **`list`:** **$O(n)$** (duyệt tuần tự từng phần tử từ đầu đến khi gặp hoặc hết danh sách).
- **Ước lượng số phép so sánh cho $100.000$ lần tra trên $200.000$ thành viên:**
  - **`dict`:** Khoảng **$100.000$ phép so sánh** (trung bình $\approx 1$ phép so sánh mỗi lần tra), hoàn thành trong vài phần trăm giây.
  - **`list`:** Trung bình mỗi lần tra cần $200.000 / 2 = 100.000$ phép so sánh (tệ nhất $200.000$ nếu không có), tổng cộng khoảng **$10^{10}$ (10 tỷ) phép so sánh**, mất hàng chục giây đến hàng phút.

## 4. Chuẩn hóa số điện thoại

- **Vì sao phải chuẩn hóa trước khi tra `dict`:** Khách hàng hoặc thu ngân có thể nhập cùng một số theo nhiều định dạng như `"0912 345 678"`, `"0912.345.678"` hay `"0912345678"`. Hàm `normalize_phone` loại bỏ khoảng trắng và dấu chấm để đưa mọi biến thể về một khóa chuẩn duy nhất `"0912345678"`.
- **Điều gì xảy ra nếu bỏ bước này:** Python coi `"0912 345 678"` và `"0912345678"` là hai chuỗi khác nhau (khác giá trị băm và không bằng nhau khi so khóa). Khi đó thu ngân tra điểm sẽ báo nhầm là không có thành viên, còn khi đăng ký sẽ tạo thành hai thẻ trùng nhau cho cùng một khách hàng.
