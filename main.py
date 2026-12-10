"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank."""
from tiet_kiem import money, parse_money, parse_rate
from tiet_kiem import balance_after, months_to_reach, yearly_table


def show_menu():
    """In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high."""
    value = input(prompt).strip()
    if not value.isdigit() or not low <= int(value) <= high:
        raise ValueError(message)
    return int(value)


def main():
    """Vòng lặp menu chính."""
    principal = None
    rate_bp = None
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                try:
                    new_principal = parse_money(input("Tiền gửi (đồng): "))
                    new_rate = parse_rate(input("Lãi suất (%/năm): "))
                    principal = new_principal
                    rate_bp = new_rate
                    print(f"Đã lưu: gửi {money(principal)}, lãi {rate_bp / 100:.2f}%/năm.")
                except ValueError as e:
                    print(f"Lỗi: {e}")
            case "2":
                if principal is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                else:
                    try:
                        months = read_count(
                            "Số tháng: ", 1, 600,
                            "Số tháng phải là số nguyên từ 1 đến 600"
                        )
                        result = balance_after(principal, rate_bp, months)
                        print(f"Sau {months} tháng: {money(result)}")
                    except ValueError as e:
                        print(f"Lỗi: {e}")
            case "3":
                if principal is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                else:
                    try:
                        target_text = input("Số tiền mục tiêu (đồng): ").strip()
                        if not target_text.isdigit() or int(target_text) <= 0:
                            raise ValueError("Số tiền mục tiêu phải là số nguyên dương")
                        target = int(target_text)
                        months = months_to_reach(principal, rate_bp, target)
                        print(f"Cần {months} tháng để đạt {money(target)}.")
                    except ValueError as e:
                        print(f"Lỗi: {e}")
            case "4":
                if principal is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                else:
                    try:
                        years = read_count(
                            "Số năm: ", 1, 50,
                            "Số năm phải là số nguyên từ 1 đến 50"
                        )
                        result = yearly_table(principal, rate_bp, years)
                        for i, balance in enumerate(result, 1):
                            print(f"Năm {i}: {money(balance)}")
                    except ValueError as e:
                        print(f"Lỗi: {e}")
            case "5":
                print("Cảm ơn quý khách. Hẹn gặp lại!")
                break
            case _:
                print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5")


if __name__ == "__main__":
    main()
