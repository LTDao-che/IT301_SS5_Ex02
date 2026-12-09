# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Tiền gửi (`str` -> `int`), lãi suất (`str` -> điểm cơ bản `int`) | `Đã lưu: gửi <tiền>đ, lãi <rate_bp / 100:.2f>%/năm.` | Sai định dạng/ngoài khoảng: `Lỗi: <thông báo>`, giữ nguyên cấu hình cũ |
| 2 | Số tháng (`str` -> `int` từ `1` đến `600`) | `Sau <n> tháng: <tiền>đ` | Chưa cấu hình: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; Sai số tháng: `Lỗi: Số tháng phải là số nguyên từ 1 đến 600` |
| 3 | Mục tiêu (`str` -> `int`) | `Cần <k> tháng để đạt <tiền>đ.` (`0` tháng nếu đã đạt) | Chưa cấu hình: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; Lãi tháng = `0`: `Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu`; Quá `600` tháng: `Lỗi: Cần hơn 600 tháng để đạt mục tiêu` |
| 4 | Số năm (`str` -> `int` từ `1` đến `50`) | Từng dòng `Năm <i>: <tiền>đ` (`i` từ `1` đến `years`) | Chưa cấu hình: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; Sai số năm: `Lỗi: Số năm phải là số nguyên từ 1 đến 50` |
| 5 | Lựa chọn (`str` = `"5"`) | `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` rồi thoát | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại |

## 2. Luồng chương trình
1. Khởi tạo `principal = None`, `rate_bp = None` trong `main()`.
2. Lặp vô hạn:
   - In menu bằng `show_menu()` và đọc lựa chọn (`choice`).
   - Nếu chọn `1`: hỏi tiền gửi và lãi suất, kiểm tra hợp lệ rồi lưu lại; sai thì báo `Lỗi: ...`.
   - Nếu chọn `2`, `3` hoặc `4`: kiểm tra đã nhập mục `1` chưa (chưa thì báo `Chưa nhập tiền gửi và lãi suất (chức năng 1).`), sau đó gọi xử lý tương ứng và bắt `ValueError` nếu có.
   - Nếu chọn `5`: in `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` và dừng.
   - Các trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và lặp tiếp.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `balance_after` | `months <= 0` -> trả về `principal` | Lấy `prev = balance_after(principal, rate_bp, months - 1)`, trả về `prev + prev * rate_bp // 120000` | `months` giảm `1` sau mỗi lần gọi nên luôn về `<= 0` |
| `months_to_reach` | `current >= target` -> trả về số tháng đã đếm; báo lỗi nếu lãi tháng `<= 0` hoặc đã qua `600` tháng | Tăng số tháng thêm `1` và gọi tiếp với số dư mới `current + current * rate_bp // 120000` | Lãi bằng `0` thì dừng ngay báo lỗi; có lãi thì số dư tăng dần đến khi đạt mục tiêu hoặc chạm mốc `600` tháng |
| `yearly_table` | `years <= 0` -> trả về `[]` | Lấy danh sách các năm trước `yearly_table(principal, rate_bp, years - 1)` rồi nối thêm số dư cuối năm `years` | `years` giảm `1` mỗi bước nên luôn chạm `<= 0` |

## 4. Độ sâu đệ quy và giới hạn 600 tháng
- `months_to_reach` đi tối đa `600` bước đệ quy (tương đương `600` tháng = `50` năm).
- Mốc `600` thấp hơn giới hạn đệ quy mặc định của Python (khoảng `1000` tầng), nên khi mục tiêu quá lớn so với lãi suất thì chương trình báo lỗi `Cần hơn 600 tháng để đạt mục tiêu` gọn gàng thay vì dính `RecursionError`.