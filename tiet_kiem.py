"""Nghiệp vụ tiết kiệm tích lũy Techcombank (số nguyên, đồng; lãi theo điểm cơ bản/năm)."""

MAX_MONTHS = 600
MAX_YEARS = 50
MIN_PRINCIPAL = 1_000_000
MAX_PRINCIPAL = 10_000_000_000
MAX_RATE_PERCENT = 20


def money(amount):
    """Định dạng số nguyên đồng thành chuỗi kiểu Việt Nam, ví dụ 100000000 -> '100.000.000đ'."""
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_money(text):
    """Đổi chuỗi tiền gửi thành số nguyên từ 1.000.000 đến 10.000.000.000; sai báo ValueError."""
    cleaned = str(text).strip().replace(".", "").replace(",", "")
    if not cleaned.isdigit():
        raise ValueError("Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000")
    amount = int(cleaned)
    if amount < MIN_PRINCIPAL or amount > MAX_PRINCIPAL:
        raise ValueError("Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000")
    return amount


def parse_rate(text):
    """Đổi chuỗi lãi suất (%/năm, hỗ trợ dấu phẩy hoặc chấm, tối đa 2 số lẻ, 0..20) sang điểm cơ bản (int)."""
    cleaned = str(text).strip().replace(",", ".")
    if not cleaned or cleaned.count(".") > 1:
        raise ValueError("Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân")

    if "." in cleaned:
        whole_part, frac_part = cleaned.split(".")
        if (whole_part and not whole_part.isdigit()) or (frac_part and not frac_part.isdigit()):
            raise ValueError("Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân")
        if not whole_part and not frac_part:
            raise ValueError("Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân")
        if len(frac_part) > 2:
            raise ValueError("Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân")
        whole_val = int(whole_part) if whole_part else 0
        frac_val = int(frac_part.ljust(2, "0"))
    else:
        if not cleaned.isdigit():
            raise ValueError("Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân")
        whole_val = int(cleaned)
        frac_val = 0

    rate_bp = whole_val * 100 + frac_val
    if rate_bp < 0 or rate_bp > MAX_RATE_PERCENT * 100:
        raise ValueError("Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân")
    return rate_bp


def balance_after(principal, rate_bp, months):
    """Tính số dư sau months tháng bằng đệ quy (không dùng vòng lặp)."""
    # Trường hợp cơ sở: 0 tháng hoặc nhỏ hơn thì số dư giữ nguyên tiền gửi ban đầu
    if months <= 0:
        return principal

    # Bước đệ quy: lấy số dư tháng trước rồi cộng lãi tháng hiện tại
    prev_balance = balance_after(principal, rate_bp, months - 1)
    monthly_interest = prev_balance * rate_bp // 120000
    return prev_balance + monthly_interest


def months_to_reach(principal, rate_bp, target, month=0):
    """Trả về số tháng ít nhất để số dư >= target bằng đệ quy; lỗi nếu không đạt hoặc > 600 tháng."""
    # Trường hợp cơ sở: đã đạt hoặc vượt mục tiêu
    if principal >= target:
        return month

    # Dừng ngay nếu lãi tháng bằng 0 để tránh đệ quy vô hạn
    monthly_interest = principal * rate_bp // 120000
    if monthly_interest <= 0:
        raise ValueError("Số dư không tăng, không bao giờ đạt mục tiêu")

    # Chặn mốc 600 tháng để không vượt quá giới hạn đệ quy
    if month >= MAX_MONTHS:
        raise ValueError("Cần hơn 600 tháng để đạt mục tiêu")

    # Bước đệ quy: tự gọi lại chính nó với số dư và số tháng tăng thêm 1
    next_balance = principal + monthly_interest
    return months_to_reach(next_balance, rate_bp, target, month + 1)


def yearly_table(principal, rate_bp, years):
    """Trả về danh sách số dư cuối năm 1..years bằng đệ quy (không dùng vòng lặp)."""
    # Trường hợp cơ sở: 0 năm trả về danh sách rỗng
    if years <= 0:
        return []

    # Bước đệ quy: ghép số dư cuối năm hiện tại vào danh sách các năm trước
    previous_years = yearly_table(principal, rate_bp, years - 1)
    end_of_year_balance = balance_after(principal, rate_bp, years * 12)
    return previous_years + [end_of_year_balance]