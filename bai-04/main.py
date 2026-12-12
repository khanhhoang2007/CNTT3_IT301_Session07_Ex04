"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""

from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    text = input(prompt).strip()
    try:
        return int(text)
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")


def show_route(route):
    """Chức năng 1: in "1. A -> 2. B -> ..."."""
    if not route:
        print("Lộ trình trống.")
        return
    stops = [f"{i}. {name}" for i, name in enumerate(route, start=1)]
    print(" -> ".join(stops))


def arrange_menu(route):
    """Chức năng 4, menu phụ: 1 đảo ngược, 2 bắt đầu từ điểm thứ k."""
    print("1. Đảo ngược  2. Bắt đầu từ điểm thứ k")
    choice = input("Chọn thao tác: ").strip()
    if choice == "1":
        swaps = reverse_route(route)
        print(f"Đã đảo ngược lộ trình (đổi chỗ {swaps} lần).")
    elif choice == "2":
        k = read_pos("Bắt đầu từ điểm thứ: ")
        swaps = rotate_route(route, k)
        print(f"Đã bắt đầu từ {route[0]} (đổi chỗ {swaps} lần).")
    else:
        raise ValueError("Lựa chọn không hợp lệ")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                show_route(route)
            elif choice == "2":
                pos = read_pos("Vị trí chèn: ")
                name = input("Tên điểm dừng: ")
                shifts = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {shifts} điểm).")
            elif choice == "3":
                pos = read_pos("Vị trí xóa: ")
                name, shifts = remove_stop(route, pos)
                print(f"Đã xóa {name} (dịch {shifts} điểm).")
            elif choice == "4":
                arrange_menu(route)
            elif choice == "5":
                print("Tạm biệt!")
                break
            else:
                raise ValueError("Lựa chọn không hợp lệ")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
