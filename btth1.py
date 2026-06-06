blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]

# Tên hàm: find_blood_bag_index
# Input: inventory (list), blood_id (str)
# Output: index (int), -1 nếu không tìm thấy
# Pseudocode:
# Duyệt từng túi máu trong danh sách
# Kiểm tra mã túi máu
# Trả về vị trí nếu tìm thấy
# Trả về -1 nếu không tìm thấy

# Tên hàm: display_inventory
# Input: inventory (list)
# Output: None
# Pseudocode:
# Kiểm tra kho có rỗng không
# Duyệt danh sách
# Tách chuỗi bằng split()
# In thông tin từng túi máu
# Cộng dồn tổng thể tích
# In tổng thể tích

# Tên hàm: add_blood_bag
# Input: inventory (list)
# Output: None
# Pseudocode:
# Nhập thông tin túi máu
# Chuẩn hóa dữ liệu
# Kiểm tra dữ liệu hợp lệ
# Kiểm tra trùng mã
# Ghép chuỗi bằng join()
# Thêm vào danh sách bằng append()

# Tên hàm: update_expiry
# Input: inventory (list)
# Output: None
# Pseudocode:
# Nhập mã túi máu
# Tìm vị trí túi máu
# Tách chuỗi bằng split()
# Sửa ngày hết hạn
# Ghép lại bằng join()
# Gán đè vào danh sách

# Tên hàm: remove_blood_bag
# Input: inventory (list)
# Output: None
# Pseudocode:
# Nhập mã túi máu
# Tìm vị trí túi máu
# Xóa bằng pop()
# Thông báo kết quả


def find_blood_bag_index(inventory, blood_id):
    blood_id = blood_id.strip().upper()

    for index, bag in enumerate(inventory):
        if bag.startswith(blood_id + "-"):
            return index

    return -1


def display_inventory(inventory):
    if len(inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    total_volume = 0

    print("""
--- DANH SÁCH KHO MÁU ---
Mã Túi | Người Hiến       | Nhóm Máu | Thể Tích | Ngày Hết Hạn
--------------------------------------------------------------""")

    for bag in inventory:
        data = bag.split("-")

        blood_id = data[0]
        donor_name = data[1]

        if data[3].isdigit():
            blood_group = data[2]
            volume = int(data[3])
            expiry_date = data[4]
        else:
            blood_group = data[2] + "-"
            volume = int(data[4])
            expiry_date = data[5]

        total_volume += volume

        print(
            f"{blood_id:<6} | {donor_name:<16} | {blood_group:<8} | {volume} ml   | {expiry_date}"
        )

    print("--------------------------------------------------------------")
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory):
    print("--- NHẬP TÚI MÁU MỚI ---")

    blood_id = input("Nhập mã túi máu mới: ").strip().upper()

    if blood_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    if find_blood_bag_index(inventory, blood_id) != -1:
        print(f"Lỗi: Mã túi máu {blood_id} đã tồn tại! Vui lòng nhập mã khác.")
        return

    donor_name = input("Nhập tên người hiến: ").strip().title()

    if donor_name == "":
        print("Lỗi: Tên người hiến không được để trống!")
        return

    blood_group = input("Nhập nhóm máu: ").strip().upper()

    volume = input("Nhập thể tích (ml): ").strip()

    if not volume.isdigit() or int(volume) <= 0:
        print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry_date = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    new_bag = "-".join([
        blood_id,
        donor_name,
        blood_group,
        volume,
        expiry_date
    ])

    inventory.append(new_bag)

    print(f"\nThành công: Đã nhập túi máu {blood_id} vào kho!")
    print(new_bag)


def update_expiry(inventory):
    print("--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    blood_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()

    if blood_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, blood_id)

    if index == -1:
        print(f"Lỗi: Không tìm thấy túi máu {blood_id} trong kho!")
        return

    new_expiry = input("Nhập ngày hết hạn mới: ").strip()

    data = inventory[index].split("-")

    data[-1] = new_expiry

    inventory[index] = "-".join(data)

    print(f"Thành công: Đã cập nhật ngày hết hạn cho túi máu {blood_id}!")


def remove_blood_bag(inventory):
    print("--- XUẤT / HỦY TÚI MÁU ---")

    blood_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()

    if blood_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, blood_id)

    if index == -1:
        print(f"Lỗi: Không tìm thấy túi máu {blood_id} trong kho!")
        return

    inventory.pop(index)

    print(f"Thành công: Đã xuất túi máu {blood_id} khỏi kho!")


def main():
    while True:
        choice = input("""
=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình
========================================
Chọn chức năng (1-5): """)

        match choice:
            case "1":
                display_inventory(blood_inventory)

            case "2":
                add_blood_bag(blood_inventory)

            case "3":
                update_expiry(blood_inventory)

            case "4":
                remove_blood_bag(blood_inventory)

            case "5":
                print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


main()