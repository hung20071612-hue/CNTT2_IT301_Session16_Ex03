# Phân tích và thiết kế: báo cáo bán chạy FPT Shop

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem báo cáo bán chạy | Lựa chọn `"1"` (`str`) | `<stt>. <mã>: <số máy> máy` (số máy giảm dần, cùng số theo mã tăng dần), sau đó là các dòng `Bỏ qua dòng <k>: ...` theo thứ tự xuất hiện | Rỗng: `Chưa có dòng bán`; mã trống: `Bỏ qua dòng <k>: mã máy trống`; số lượng sai (`0`, `-1`, `x`, `2.5`): `Bỏ qua dòng <k>: số lượng '<qty>' không hợp lệ` |
| 2. Thêm dòng bán | Mã mẫu máy, số lượng (`str`) | `Đã thêm dòng <k>` (chưa lọc khi thêm; báo cáo sẽ tự bỏ qua dòng hỏng) | Không dừng khi nhập dữ liệu sai |
| 3. Đo bản cũ và bản mới | Lựa chọn `"3"` (`str`) | Bảng `n \| bản cũ (ms) \| bản mới (ms)` cho `n = 500, 1000, 2000` (50 mẫu máy, hạt giống 10) | Chạy cùng đầu vào cho `slow_report` và `sales_report` |
| 4. Thoát / nhập sai | `"4"` hoặc khác (`str`) | `Tạm biệt!` và thoát | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo `sales = make_sales()`.
2. Lặp vô hạn: gọi `show_menu()`, đọc lựa chọn.
3. Nhánh `"1"`: gọi `sales_report(sales)` (không sửa `sales`); rỗng thì in `Chưa có dòng bán`, ngược lại in từng dòng báo cáo và dòng bỏ qua.
4. Nhánh `"2"`: nhập mã mẫu và số lượng; gọi `add_sale(sales, ma, so_luong)` rồi in `Đã thêm dòng {so_dong}`.
5. Nhánh `"3"`: gọi `benchmark()` và in bảng so sánh.
6. Nhánh `"4"`: in `Tạm biệt!` rồi `break`. Nhánh khác in thông báo lỗi lựa chọn.

## 3. Vì sao slow_report chậm

Đặt `n` là số dòng bán, `U` là tổng số máy bán hợp lệ, `m` là số mẫu máy phân biệt:

- **Tạo `units`:** `units.extend([m] * int(q))` tạo mỗi chiếc máy bán ra thành 1 phần tử → tốn $O(U)$ thời gian và **$O(U)$ bộ nhớ phụ** (phình rất nhanh khi số lượng mỗi hóa đơn lớn).
- **Đếm từng mẫu:** duyệt hết `U` phần tử; với mỗi mẫu mới gặp phải kiểm tra `all(...)` $O(m)$ và gọi `units.count(m)` $O(U)$ → tổng **$O(U \cdot m)$** — **đây là phần chậm nhất** của hàm.
- **Sắp xếp:** Bubble sort không có cờ dừng sớm → $O(m^2)$.
- **Tổng thời gian:** $O(n + U \cdot m + m^2)$.

## 4. Thiết kế sales_report và vì sao cùng kết quả

- **Cấu trúc lưu:** dùng dictionary `tong_theo_ma` (`ma -> tổng số máy`) và list `bo_qua`. Duyệt `sales` đúng 1 lượt: $O(n)$ thời gian, bộ nhớ phụ $O(m + s)$ (với `s <= n` là số dòng lỗi).
- **Thuật toán sắp xếp:** dùng **Merge sort** tự cài theo khóa `(-so_may, ma)` — đảm bảo $O(m \log m)$ ổn định trong mọi trường hợp kể cả khi `m` tăng lớn (không rơi về $O(m^2)$ như Bubble/Insertion sort). Tổng độ phức tạp: **$O(n + m \log m)$**.
- **Vì sao chắc chắn giống `slow_report`:** giữ nguyên thứ tự kiểm tra (`strip().upper()`, nhánh `if not ma` trước `elif not so_chu.isdigit() or int(so_chu) == 0`), giữ nguyên chuỗi `qty` gốc khi ghi dòng bỏ qua, đếm `k` từ 1, cùng khóa xếp `(-so_may, ma)`, không sửa `sales` gốc.

## 5. Bảng số đo trên máy của bạn

| n | bản cũ (ms) | bản mới (ms) |
|---|---|---|
| 500 | 7.2 | 1.0 |
| 1000 | 13.9 | 1.1 |
| 2000 | 36.1 | 2.4 |

Phiên bản Python, máy đo: Python 3.10.16, Linux x86_64 (chạy qua môi trường kiểm thử; khi nộp từ máy cá nhân có thể chạy lại chức năng 3 để cập nhật số máy bạn).

## 6. Nghiên cứu mở rộng: collections.Counter

- `Counter.most_common()` trả danh sách `(phần tử, số lượng)` giảm dần theo số lượng, **nhưng khi cùng số lượng sẽ giữ thứ tự xuất hiện trước (insertion order)** chứ **không** sắp theo thứ tự chữ của mã. Vì vậy trên `make_sales()`, `most_common()` cho `SS-A55` (xuất hiện ở dòng 2) đứng trước `OPPO-A3` (dòng 7) → **không khớp** `slow_report`.
- Để đúng yêu cầu "cùng số thì theo mã", cần sắp lại: `sorted(dem.items(), key=lambda x: (-x[1], x[0]))`.
- Kết quả chạy `nghien_cuu.py` (Python 3.10.16, `n = 200.000`, 200 mẫu):
  - `most_common()` khớp bản cũ: `False` (`['1. IP15-128: 3 máy', '2. SS-A55: 3 máy', '3. OPPO-A3: 3 máy', '4. RN13: 1 máy']`)
  - `Counter + sorted()` khớp `slow_report` và `sales_report`: `True`
  - Thời gian: `sales_report = 279.8 ms` | `Counter + sorted = 310.5 ms`

Nguồn đã đọc: Tài liệu thư viện chuẩn Python — module `collections`, lớp `Counter` và phương thức `Counter.most_common` (đối chiếu trực tiếp docstring qua `inspect.getdoc(collections.Counter.most_common)`).
