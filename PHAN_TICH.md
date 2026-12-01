# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | `text` (`str`) | Số nguyên `int` từ `0` đến `23` (vd: `"20:15"` -> `20`) | Thừa khoảng trắng hai đầu (`" 09:05 "`): `9`; sai định dạng/ngoài khoảng (`"24:10"`, `"07:60"`, `"9:05"`, `"ab:cd"`, `""` hoặc không phải `str`): `None` |
| `count_by_hour(times)` | `times` (`list` / iterable các chuỗi `str`) | Bộ `(counts, invalid_count)`: `counts` là `list` 24 số nguyên (`0..23`), `invalid_count` là `int` | Dòng lỗi được bỏ qua và tăng `invalid_count`, không dừng chương trình; danh sách rỗng hoặc toàn lỗi trả về `counts` toàn `0` |
| `peak_hour_message(times)` | `times` (`list` / iterable các chuỗi `str`) | Chuỗi `str`: `"Giờ cao điểm: HH:00 - HH:59 (X đơn). Bỏ qua Y dòng lỗi."` (giờ 2 chữ số, vd `00:00 - 00:59`, `08:00 - 08:59`) | Bằng số đơn: chọn giờ sớm hơn (`>`); không có đơn hợp lệ: `"Chưa có đơn hàng hợp lệ. Bỏ qua Y dòng lỗi."` |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

Chỉ cần đếm số đơn theo từng khung giờ tròn trong ngày (`0` đến `23`) để tìm giờ có nhiều đơn nhất mà không cần lưu từng đơn hay truy xuất lại chi tiết từng đơn, nên chỉ cần 24 ô đếm là đủ.

Sau khi chạy kịch bản `times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]` (`invalid_count = 3`):

| Giờ | Số đơn |
|---|---|
| `9` | `1` |
| `13` | `2` |
| `20` | `3` |
| `21` | `2` |

## 3. Các bước kiểm tra trong parse_hour

1. Kiểm tra `isinstance(text, str)` và chuẩn hóa `s = text.strip()` (xử lý thừa khoảng trắng hai đầu).
2. Kiểm tra `len(s) == 5`.
3. Kiểm tra `s[2] == ":"`.
4. Kiểm tra `s[:2].isdigit()` và `s[3:].isdigit()`.
5. Ép `hour = int(s[:2])`, `minute = int(s[3:])` và kiểm tra `0 <= hour <= 23` và `0 <= minute <= 59`.
6. Trả về `hour`.

Cần kiểm tra độ dài và dấu `:` trước khi gọi `int()` để loại sớm chuỗi sai cấu trúc, tránh cắt lát sai chỉ số hoặc nhận nhầm chuỗi số dài/có dấu `+`, `-` không đúng chuẩn `"HH:MM"`.

## 4. Mã giả của peak_hour_message

```text
HAM peak_hour_message(times):
    counts, invalid_count = count_by_hour(times)
    max_count = 0
    best_hour = None

    VOI h TU 0 DEN 23:
        # Dùng ">" (không dùng ">=") để giữ khung giờ sớm hơn khi số đơn bằng nhau
        NEU counts[h] > max_count:
            max_count = counts[h]
            best_hour = h

    NEU best_hour IS None:
        TRA VE "Chưa có đơn hàng hợp lệ. Bỏ qua " + invalid_count + " dòng lỗi."

    TRA VE "Giờ cao điểm: " + dinh_dang_2_so(best_hour) + ":00 - " + dinh_dang_2_so(best_hour) + ":59 (" + max_count + " đơn). Bỏ qua " + invalid_count + " dòng lỗi."
```

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | `O(1)` | `O(1)` |
| `count_by_hour` | `O(n)` | `O(1)` |
| `peak_hour_message` | `O(n)` | `O(1)` |

So với cách lưu tất cả các giờ rồi sắp xếp:
Cách lưu toàn bộ giờ vào list rồi sắp xếp tốn thời gian `O(n log n)` và bộ nhớ phụ `O(n)` tỉ lệ theo số đơn. Cách dùng 24 ô đếm chỉ duyệt một lần `O(n)` và dùng mảng cố định 24 phần tử `O(1)`, nhanh và tiết kiệm bộ nhớ hơn rõ rệt khi lượng đơn lớn.

## 6. Thêm khung giờ vắng nhất

Duyệt `h` từ `0` đến `23`, chỉ xét các ô có `counts[h] > 0` (có ít nhất 1 đơn) và cập nhật `min_count`, `quietest_hour` khi `counts[h] < min_count` (dùng `<` để giữ giờ sớm hơn nếu bằng nhau). Độ phức tạp không thay đổi (thời gian `O(n)`, bộ nhớ phụ `O(1)`) vì chỉ quét thêm tối đa 24 ô cố định.