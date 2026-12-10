"""Chương trình menu dòng lệnh đặt cọc CellphoneS. Chạy: python main.py"""

import sys

from dat_coc import cancel_at, deposit, make_list, page, prioritize


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def _xu_ly_xem_danh_sach(customers):
    """Xử lý chức năng 1: xem toàn bộ hoặc xem một trang 3 khách."""
    print("1. Toàn bộ  2. Một trang 3 khách")
    view_choice = input("Chọn cách xem: ").strip()

    if view_choice == "1":
        print(customers.to_text())
        print(f"Tổng: {customers.count()} khách")
    elif view_choice == "2":
        start_text = input("Từ vị trí: ").strip()
        items = page(customers, start_text)
        for pos, code in items:
            print(f"{pos}. {code}")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass

    customers = make_list()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if choice == "5":
            print("Đã lưu danh sách đặt cọc. Tạm biệt!")
            break

        try:
            if choice == "1":
                _xu_ly_xem_danh_sach(customers)
            elif choice == "2":
                code_text = input("Mã khách: ").strip()
                code, pos = deposit(customers, code_text)
                print(f"Đã nhận cọc của {code}, vị trí {pos}.")
            elif choice == "3":
                code_text = input("Mã khách: ").strip()
                pos_text = input("Vị trí chèn: ").strip()
                code, pos = prioritize(customers, code_text, pos_text)
                print(f"Đã chèn {code} vào vị trí {pos}.")
            elif choice == "4":
                pos_text = input("Vị trí cần hủy: ").strip()
                code, pos = cancel_at(customers, pos_text)
                print(f"Đã hủy suất của {code} (vị trí {pos}).")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except (ValueError, IndexError) as exc:
            print(f"Lỗi: {exc}")
        except (EOFError, KeyboardInterrupt):
            print()
            break


if __name__ == "__main__":
    main()