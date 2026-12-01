# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | `(["KH01", "KH01"], 2)` | `["KH01"]` | `[]` | Sai | `["KH01"]` / `["KH01"]` |
| 2 | `(["kh01", " KH01"], 2)` | `["KH01"]` | `[]` | Sai | `["KH01"]` / `["KH01"]` |
| 3 | `(["KH09", "KH02", "KH09", "KH02"], 2)` | `["KH02", "KH09"]` | `["KH09", "KH02"]` | Sai | `["KH02", "KH09"]` / `["KH02", "KH09"]` |
| 4 | `(["KH01", "KH02", "KH01", "KH03", "KH01"], 2)` | `["KH01"]` | `["KH01"]` | Đúng | `["KH01"]` / `["KH01"]` |
| 5 | `(["KH01", "KH02"], 2)` | `[]` | `[]` | Đúng | `[]` / `[]` |
| 6 | `([], 1)` | `[]` | `[]` | Đúng | `[]` / `[]` |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | `(["KH01", "KH01"], 2)` | `if buyers.count(b) > min_orders and b not in result:` | Dùng `>` thay vì `>=`, nên khách có đúng `min_orders` đơn bị bỏ sót. |
| 2 | `(["kh01", " KH01"], 2)` | `buyers.count(b)` và `result.append(b)` | Không chuẩn hóa chuỗi (`strip().upper()`), nên chữ thường hoặc có khoảng trắng bị tính thành mã khác. |
| 3 | `(["KH09", "KH02", "KH09", "KH02"], 2)` | `return result` | Không sắp xếp tăng dần kết quả trước khi trả về. |

### Chạy tay lỗi 1
Bộ thử: `buyers = ["KH01", "KH01"]`, `min_orders = 2`.
- Lượt `b = "KH01"`: `buyers.count("KH01")` ra `2`. Điều kiện `2 > 2` là `False` nên không thêm `"KH01"`.
- Kết quả trả về: `[]` (sai, lẽ ra phải là `["KH01"]`).

### Chạy tay lỗi 2
Bộ thử: `buyers = ["kh01", " KH01"]`, `min_orders = 2`.
- Lượt `b = "kh01"`: `buyers.count("kh01")` bằng `1` (không khớp `" KH01"`). `1 > 2` là `False`.
- Lượt `b = " KH01"`: `buyers.count(" KH01")` bằng `1`. `1 > 2` là `False`.
- Kết quả trả về: `[]` (sai, lẽ ra phải là `["KH01"]`).

### Chạy tay lỗi 3
Bộ thử: `buyers = ["KH09", "KH02", "KH09", "KH02"]`, `min_orders = 2`.
- `b = "KH09"` có số lần xuất hiện `2` (nếu sửa điều kiện thành `>=`) -> thêm `"KH09"` vào `result`.
- `b = "KH02"` có số lần xuất hiện `2` -> thêm `"KH02"` vào `result`.
- Trả về `["KH09", "KH02"]` thay vì `["KH02", "KH09"]`.

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau: Với mỗi phần tử trong `n` phần tử, `count()` quét hết `n` phần tử nên tốn tối đa `n` phép so sánh; qua `n` vòng lặp là khoảng `n * n = n^2` phép so sánh.

Số lần so sánh của `in result`: Với `n` khách khác nhau, ở lượt thứ `k` (`k` từ `1` đến `n`), `result` có tối đa `k - 1` phần tử nên tốn tối đa `0 + 1 + ... + (n - 1) = n(n - 1)/2` phép so sánh.

Big-O thời gian: `O(n^2)` ; bộ nhớ phụ: `O(n)` (trường hợp xấu nhất khi cả `n` khách đều đủ điều kiện thì `result` giữ tới `n` phần tử).

Thời gian đo với 50.000 đơn: *(điền số giây thực tế bạn đo trên máy)* giây (Python *(phiên bản Python của bạn)*, máy *(tên cấu hình máy của bạn)*).

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Giữ | Cần duyệt qua danh sách đơn đầu vào để xử lý từng mã khách. |
| `buyers.count(b) > min_orders` | Sửa | Đổi sang chuẩn hóa mã trước khi đếm và dùng `>= min_orders` để nhận đúng ngưỡng. |
| `b not in result` và `append` | Sửa | Dùng mã đã chuẩn hóa (`strip().upper()`) để tránh trùng mã sau chuẩn hóa. |
| Giá trị trả về `result` | Sửa | Sắp xếp tăng dần (`result.sort()`) trước khi trả về. |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Không đúng với thực tế hàm (`O(n^2)` thời gian và `O(n)` bộ nhớ phụ ở trường hợp xấu nhất). |

## 5. Giải pháp thứ hai

Ý tưởng: Chuẩn hóa toàn bộ mã khách (`strip().upper()`), sắp xếp danh sách mã đã chuẩn hóa bằng `sorted(...)` để các mã giống nhau nằm cạnh nhau, rồi duyệt một lần để đếm số lượng liên tiếp và lấy những mã có số lần xuất hiện `>= min_orders` (đã tự động xếp tăng dần).

Mã giả:
```text
nếu buyers rỗng: trả về []
tạo list `codes` gồm các mã buyers đã chuẩn hóa (.strip().upper())
sắp xếp tăng dần `codes`
`current = codes[0]`, `cnt = 1`, `res = []`
với từng `x` từ phần tử thứ 2 của `codes` đến hết:
    nếu `x == current`:
        `cnt += 1`
    ngược lại:
        nếu `cnt >= min_orders`: thêm `current` vào `res`
        `current = x`
        `cnt = 1`
nếu `cnt >= min_orders`: thêm `current` vào `res`
trả về `res`