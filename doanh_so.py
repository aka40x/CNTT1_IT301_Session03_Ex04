# PHÂN TÍCH (Phần 1)
# - Xếp hạng: dùng sorted(staff, key=..., reverse=True). sorted() trả list MỚI nên bảng gốc (dùng để chấm công)
#   không đổi thứ tự; sort() sửa tại chỗ nên làm hỏng thứ tự bảng. sorted() ổn định (stable) nên doanh số bằng
#   nhau vẫn giữ thứ tự trong bảng. Đổi lại tốn O(n) bộ nhớ phụ, chấp nhận được.
# - best_and_worst: một lượt duyệt, thời gian O(n), bộ nhớ phụ O(1).
#   Sắp xếp rồi lấy đầu/cuối: O(n log n) thời gian, O(n) bộ nhớ phụ -> chậm hơn với hàng trăm nghìn nhân viên.
# - Bẫy 1 (bằng nhau): so sánh chặt (> và <) nên người đứng trước được giữ lại.
# - Bẫy 2 (mã/số sai): ném ValueError đúng thông báo, kiểm tra xong mới sửa nên bảng giữ nguyên.
# - Bẫy 3 (bảng rỗng): best_and_worst trả (None, None), average_sales trả None; main.py in "Chưa có nhân viên nào."
# - Bẫy 4 (menu sai): main.py in thông báo tương ứng cho menu chính và menu phụ.
# - Luồng: lặp menu chính -> đọc lựa chọn -> (menu phụ nếu có) -> gọi hàm nghiệp vụ -> in kết quả; lỗi ValueError
#   được bắt và in "Lỗi: ..." nên chương trình không dừng; chọn 5 thì thoát.
"""Nghiệp vụ bảng doanh số tháng của nhân viên bán hàng cửa hàng Thế Giới Di Động (TGDĐ) Quận 7.

Mỗi nhân viên là một list: [mã nhân viên, họ tên, doanh số tháng (triệu đồng)].
"""

SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Có sẵn. Trả về bản sao bảng mẫu."""
    return [s[:] for s in SAMPLE_STAFF]


def format_staff(s):
    """Có sẵn. "NV03 | Lê Phong | 150 triệu"."""
    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def find_staff(staff, code):
    """Nhân viên có mã code (không phân biệt hoa thường, bỏ khoảng trắng) hoặc None."""
    # chuẩn hóa mã nhập vào: bỏ khoảng trắng, đổi sang chữ hoa
    clean_code = code.strip().upper()
    for s in staff:
        if s[0].upper() == clean_code:
            return s
    return None


def add_sales(staff, code, amount_text):
    """Cộng doanh số đơn mới cho nhân viên, trả về nhân viên đó. Lỗi (bảng giữ nguyên):
    "Không có nhân viên <MÃ>", "Doanh số phải là số nguyên dương"."""
    clean_code = code.strip().upper()
    found = find_staff(staff, clean_code)
    if found is None:
        raise ValueError(f"Không có nhân viên {clean_code}")
    # kiểm tra số hợp lệ xong mới cộng, để lỗi thì bảng không đổi
    amount = parse_positive(amount_text, "Doanh số phải là số nguyên dương")
    found[2] += amount
    return found


def remove_staff(staff, code):
    """Xóa nhân viên nghỉ việc, trả về nhân viên đã xóa; không có báo ValueError("Không có nhân viên <MÃ>")."""
    clean_code = code.strip().upper()
    found = find_staff(staff, clean_code)
    if found is None:
        raise ValueError(f"Không có nhân viên {clean_code}")
    staff.remove(found)
    return found


def ranking(staff):
    """List mới xếp doanh số giảm dần; bằng nhau giữ thứ tự trong bảng; không làm đổi thứ tự của staff."""
    # sorted() tạo list mới và ổn định nên bằng nhau vẫn giữ thứ tự trong bảng
    return sorted(staff, key=lambda s: s[2], reverse=True)


def best_and_worst(staff):
    """(nhân viên doanh số cao nhất, thấp nhất) tìm trong MỘT lượt duyệt, không sắp xếp; bằng nhau lấy người đứng trước.
    Bảng rỗng trả (None, None)."""
    if not staff:
        return None, None
    best = staff[0]
    worst = staff[0]
    for s in staff[1:]:
        # so sánh chặt: bằng nhau thì không thay, giữ người đứng trước
        if s[2] > best[2]:
            best = s
        if s[2] < worst[2]:
            worst = s
    return best, worst


def count_kpi(staff, threshold_text):
    """Số nhân viên có doanh số >= ngưỡng; ngưỡng sai báo ValueError("Ngưỡng KPI phải là số nguyên dương")."""
    threshold = parse_positive(threshold_text, "Ngưỡng KPI phải là số nguyên dương")
    count = 0
    for s in staff:
        if s[2] >= threshold:
            count += 1
    return count


def average_sales(staff):
    """Doanh số trung bình (số thực) hoặc None khi bảng rỗng."""
    if not staff:
        return None
    total = 0
    for s in staff:
        total += s[2]
    return total / len(staff)