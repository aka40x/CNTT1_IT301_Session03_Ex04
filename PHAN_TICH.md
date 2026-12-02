# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | Cách xem: chuỗi `1` hoặc `2` | `1`: danh sách theo thứ tự bảng; `2`: danh sách xếp doanh số giảm dần. Mỗi dòng `<số thứ tự>. NV03 \| Lê Phong \| 150 triệu` | Bằng nhau: `NV02` đứng trước `NV04` ở cả hai cách xem. Bảng rỗng: `Chưa có nhân viên nào.` (không hỏi cách xem). Cách xem sai: `Lựa chọn không hợp lệ.` |
| 2 (2 thao tác) | Thao tác: chuỗi `1` hoặc `2`. Cộng: mã (chuỗi), doanh số (chuỗi, đổi sang số nguyên dương). Xóa: mã (chuỗi) | Cộng: `Đã cập nhật: NV05 \| Đỗ Khoa \| 85 triệu`. Xóa: `Đã xóa NV03 - Lê Phong. Còn 4 nhân viên.` | Mã không có: `Lỗi: Không có nhân viên NV09`. Doanh số không phải số nguyên dương: `Lỗi: Doanh số phải là số nguyên dương`. Lỗi thì bảng giữ nguyên. Thao tác sai: `Lựa chọn không hợp lệ.` |
| 3 | Không nhập | `Cao nhất: NV03 \| Lê Phong \| 150 triệu` và `Thấp nhất: NV05 \| Đỗ Khoa \| 60 triệu` | Bằng nhau: lấy người đứng trước trong bảng. Bảng rỗng: `Chưa có nhân viên nào.` |
| 4 (2 thống kê) | Thống kê: chuỗi `1` hoặc `2`. Với `1`: ngưỡng KPI (chuỗi, đổi sang số nguyên dương) | `1`: `Đạt KPI 100 triệu: 2/5 nhân viên.` (doanh số `>=` ngưỡng là đạt). `2`: `Doanh số trung bình: 104,0 triệu.` (một chữ số thập phân, dấu phẩy) | Ngưỡng sai: `Lỗi: Ngưỡng KPI phải là số nguyên dương`. Bảng rỗng: `Chưa có nhân viên nào.` (không chia cho 0). Thống kê sai: `Lựa chọn không hợp lệ.` |
| Menu chính, menu phụ | Chức năng: chuỗi `1` đến `5` | `5`: `Đã chốt bảng doanh số. Tạm biệt!` rồi thoát; `1` đến `4` chạy chức năng rồi in lại menu chính | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại. Menu phụ sai: `Lựa chọn không hợp lệ.` rồi về menu chính |

## 2. Luồng chương trình

```
staff = make_staff()
lặp mãi:
    in menu chính
    đọc lựa chọn (bỏ khoảng trắng hai đầu)
    nếu 1:
        nếu staff rỗng: in "Chưa có nhân viên nào."
        ngược lại: hỏi cách xem
            1 -> in staff theo thứ tự bảng
            2 -> in ranking(staff) (list mới, staff không đổi)
            khác -> "Lựa chọn không hợp lệ."
    nếu 2:
        hỏi thao tác; thử (try):
            1 -> hỏi mã, hỏi doanh số, add_sales -> in "Đã cập nhật: ..."
            2 -> hỏi mã, remove_staff -> in "Đã xóa ... Còn N nhân viên."
            khác -> "Lựa chọn không hợp lệ."
        bắt ValueError -> in "Lỗi: <thông báo>"
    nếu 3:
        best, worst = best_and_worst(staff)
        nếu best là None: in "Chưa có nhân viên nào."
        ngược lại: in hai dòng Cao nhất, Thấp nhất
    nếu 4:
        nếu staff rỗng: in "Chưa có nhân viên nào."
        ngược lại: hỏi thống kê
            1 -> hỏi ngưỡng, count_kpi -> in "Đạt KPI ...: x/N nhân viên." (ValueError -> "Lỗi: ...")
            2 -> in doanh số trung bình, một chữ số thập phân, dấu phẩy
            khác -> "Lựa chọn không hợp lệ."
    nếu 5: in lời chào, thoát vòng lặp
    khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

Các hàm trong `doanh_so.py` không gọi `input()`, `print()`; nhập xuất chỉ nằm trong `main.py`. Hàm kiểm tra dữ liệu xong mới sửa bảng, nên khi báo lỗi thì bảng giữ nguyên.

## 3. Xếp hạng: sort() hay sorted()

| | `list.sort()` | `sorted()` |
|---|---|---|
| Thứ tự bảng gốc | Sắp xếp tại chỗ, **làm đổi** thứ tự bảng | Trả list mới, bảng gốc **giữ nguyên** |
| Bộ nhớ phụ | Không tạo list mới | Thêm một list O(n) tham chiếu |
| Doanh số bằng nhau | Ổn định (stable), giữ thứ tự cũ | Ổn định (stable), giữ thứ tự cũ |

**Chọn `sorted(staff, key=lambda s: s[2], reverse=True)`.** Bảng gốc dùng để chấm công nên thứ tự không được thay đổi khi xem xếp hạng; `sort()` sẽ làm hỏng điều này, còn muốn dùng thì phải sao chép bảng trước, tức là cũng tốn bộ nhớ như `sorted()`. Phần bộ nhớ phụ O(n) chỉ chứa tham chiếu tới các dòng, chấp nhận được. Vì sắp xếp ổn định và dùng `reverse=True` (Python vẫn giữ thứ tự ban đầu của các phần tử bằng nhau khi đảo chiều), `NV02` luôn đứng trước `NV04` khi cùng 95 triệu.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n): mỗi phần tử so sánh đúng hai lần | O(1): chỉ giữ hai biến `best`, `worst` |
| Sắp xếp rồi lấy đầu, cuối | O(n log n) | O(n) nếu dùng `sorted()` (hoặc phải sao chép bảng để không đổi thứ tự) |

Cách một lượt: đặt `best = worst = staff[0]`, duyệt các phần tử còn lại, chỉ thay `best` khi doanh số **lớn hơn hẳn** và thay `worst` khi **nhỏ hơn hẳn**. Nhờ so sánh chặt, khi bằng nhau thì người đứng trước được giữ lại. Bảng rỗng trả `(None, None)`. Với hàng trăm nghìn nhân viên, O(n) nhanh hơn rõ rệt so với O(n log n) và không cần thêm bộ nhớ, nên đề yêu cầu không sắp xếp.