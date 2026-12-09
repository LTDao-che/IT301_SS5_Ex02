"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import (
    MAX_MONTHS,
    MAX_YEARS,
    money,
    parse_money,
    parse_rate,
    balance_after,
    months_to_reach,
    yearly_table,
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    raw = input(prompt).strip()
    if not raw.isdigit():
        raise ValueError(message)
    value = int(raw)
    if value < low or value > high:
        raise ValueError(message)
    return value


def _handle_setup():
    """Chức năng 1: nhập tiền gửi và lãi suất."""
    principal_text = input("Tiền gửi (đồng): ")
    rate_text = input("Lãi suất (%/năm): ")
    principal = parse_money(principal_text)
    rate_bp = parse_rate(rate_text)
    print(f"Đã lưu: gửi {money(principal)}, lãi {rate_bp / 100:.2f}%/năm.")
    return principal, rate_bp


def _handle_balance_after(principal, rate_bp):
    """Chức năng 2: tính và in số dư sau n tháng."""
    months = read_count(
        "Số tháng: ",
        1,
        MAX_MONTHS,
        f"Số tháng phải là số nguyên từ 1 đến {MAX_MONTHS}",
    )
    result = balance_after(principal, rate_bp, months)
    print(f"Sau {months} tháng: {money(result)}")


def _handle_months_to_reach(principal, rate_bp):
    """Chức năng 3: nhập mục tiêu và in số tháng cần đạt."""
    target_text = input("Số tiền mục tiêu (đồng): ")
    target = parse_money(target_text)
    months_needed = months_to_reach(principal, rate_bp, target)
    print(f"Cần {months_needed} tháng để đạt {money(target)}.")


def _handle_yearly_table(principal, rate_bp):
    """Chức năng 4: nhập số năm và in bảng số dư cuối mỗi năm."""
    years = read_count(
        "Số năm: ",
        1,
        MAX_YEARS,
        f"Số năm phải là số nguyên từ 1 đến {MAX_YEARS}",
    )
    balances = yearly_table(principal, rate_bp, years)
    for year_index, end_balance in enumerate(balances, start=1):
        print(f"Năm {year_index}: {money(end_balance)}")


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    principal = None
    rate_bp = None

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            try:
                principal, rate_bp = _handle_setup()
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice in ("2", "3", "4"):
            if principal is None or rate_bp is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                continue
            try:
                if choice == "2":
                    _handle_balance_after(principal, rate_bp)
                elif choice == "3":
                    _handle_months_to_reach(principal, rate_bp)
                elif choice == "4":
                    _handle_yearly_table(principal, rate_bp)
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()