import csv
import os
import matplotlib.pyplot as plt
from typing import List, Dict


FILE_NAME = "data.csv"


def load_data():
    players = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                row["so_tran"] = int(row["so_tran"])
                row["ban_thang"] = int(row["ban_thang"])
                row["kien_tao"] = int(row["kien_tao"])
                row["diem_thanh_tich"] = int(row["diem_thanh_tich"])
                players.append(row)
    return players


def save_data(players: List[Dict]):
    with open(FILE_NAME, mode="w", encoding="utf-8", newline="") as f:
        fieldnames = ["ma_ct", "ten_ct", "so_tran", "ban_thang", "kien_tao",
                      "diem_thanh_tich", "danh_hieu"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(players)


def tinh_diem(ban_thang, kien_tao):
    diem = ban_thang * 2 + kien_tao
    if diem > 40:
        danh_hieu = "Vàng"
    elif diem > 20:
        danh_hieu = "Bạc"
    else:
        danh_hieu = "Đồng"
    return diem, danh_hieu


def show_players(players):
    print("\n===== DANH SÁCH CẦU THỦ =====")
    if not players:
        print("Danh sách trống!")
        return

    print("{:<8} {:<15} {:<8} {:<10} {:<10} {:<15} {:<10}".format(
        "Mã", "Tên", "Trận", "Bàn", "Kiến tạo", "Điểm", "Danh hiệu"
    ))
    for p in players:
        print("{:<8} {:<15} {:<8} {:<10} {:<10} {:<15} {:<10}".format(
            p["ma_ct"], p["ten_ct"], p["so_tran"], p["ban_thang"],
            p["kien_tao"], p["diem_thanh_tich"], p["danh_hieu"]
        ))


def add_player(players):
    print("\n===== THÊM CẦU THỦ =====")
    ma = input("Nhập mã cầu thủ: ")

    if any(p["ma_ct"] == ma for p in players):
        print("Mã cầu thủ đã tồn tại.")
        return

    ten = input("Tên cầu thủ: ")
    so_tran = int(input("Số trận: "))
    ban_thang = int(input("Bàn thắng: "))
    kien_tao = int(input("Kiến tạo: "))

    if so_tran < 0 or ban_thang < 0 or kien_tao < 0:
        print("Chỉ số không hợp lệ (>=0).")
        return

    diem, danh_hieu = tinh_diem(ban_thang, kien_tao)

    players.append({
        "ma_ct": ma,
        "ten_ct": ten,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao,
        "diem_thanh_tich": diem,
        "danh_hieu": danh_hieu
    })
    print("Thêm thành công!")


def update_player(players):
    print("\n===== CẬP NHẬT =====")
    ma = input("Nhập mã cầu thủ: ")
    for p in players:
        if p["ma_ct"] == ma:
            print("Cập nhật cho:", p["ten_ct"])
            bt = int(input("Bàn thắng mới: "))
            kt = int(input("Kiến tạo mới: "))

            p["ban_thang"] = bt
            p["kien_tao"] = kt

            diem, danh_hieu = tinh_diem(bt, kt)
            p["diem_thanh_tich"] = diem
            p["danh_hieu"] = danh_hieu

            print("Cập nhật thành công!")
            return

    print("Không tìm thấy cầu thủ.")


def delete_player(players):
    print("\n===== XÓA =====")
    ma = input("Nhập mã cần xóa: ")

    for p in players:
        if p["ma_ct"] == ma:
            confirm = input("Bạn chắc muốn xóa? (y/n): ")
            if confirm == "y":
                players.remove(p)
                print("Đã xóa.")
            return
    print("Không tìm thấy cầu thủ.")


def search_player(players):
    print("\n===== TÌM KIẾM =====")
    key = input("Nhập tên hoặc mã: ").lower()

    result = [p for p in players if key in p["ten_ct"].lower() or p["ma_ct"].lower() == key]

    if result:
        show_players(result)
    else:
        print("Không tìm thấy.")


def sort_players(players):
    print("\n1. Sắp xếp theo Điểm giảm dần")
    print("2. Sắp xếp theo Bàn thắng giảm dần")
    choice = input("Chọn: ")

    if choice == "1":
        players.sort(key=lambda x: x["diem_thanh_tich"], reverse=True)
    elif choice == "2":
        players.sort(key=lambda x: x["ban_thang"], reverse=True)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    print("Đã sắp xếp.")


def statistic(players):
    print("\n===== THỐNG KÊ =====")
    vang = sum(1 for p in players if p["danh_hieu"] == "Vàng")
    bac = sum(1 for p in players if p["danh_hieu"] == "Bạc")
    dong = sum(1 for p in players if p["danh_hieu"] == "Đồng")

    print("Vàng:", vang)
    print("Bạc:", bac)
    print("Đồng:", dong)

    return vang, bac, dong


def draw_chart(players):
    vang, bac, dong = statistic(players)

    labels = ["Vàng", "Bạc", "Đồng"]
    values = [vang, bac, dong]

    plt.pie(values, labels=labels, autopct="%1.1f%%")
    plt.title("THỐNG KÊ DANH HIỆU")
    plt.show()


def menu():
    players = load_data()

    while True:
        print("\n================ MENU ================")
        print("1. Hiển thị danh sách")
        print("2. Thêm cầu thủ")
        print("3. Cập nhật")
        print("4. Xóa")
        print("5. Tìm kiếm")
        print("6. Sắp xếp")
        print("7. Thống kê danh hiệu")
        print("8. Vẽ biểu đồ danh hiệu")
        print("9. Lưu file CSV")
        print("10. Thoát")
        print("======================================")

        ch = input("Chọn chức năng: ")

        match ch:
            case "1": show_players(players)
            case "2": add_player(players)
            case "3": update_player(players)
            case "4": delete_player(players)
            case "5": search_player(players)
            case "6": sort_players(players)
            case "7": statistic(players)
            case "8": draw_chart(players)
            case "9": save_data(players); print("Đã lưu.")
            case "10":
                save_data(players)
                print("Dữ liệu đã được lưu. Thoát chương trình.")
                break
            case _:
                print("Lựa chọn không hợp lệ!")


menu()
