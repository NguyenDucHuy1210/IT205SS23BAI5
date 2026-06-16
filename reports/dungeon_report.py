from colorama import Fore, Style, init

# Khởi tạo thư viện bên thứ 3 colorama giúp in chữ có màu sắc trên terminal
init(autoreset=True)

def display_players(records: list) -> None:
    """Chức năng 1: Hiển thị danh sách người chơi (Bẫy dữ liệu 2)."""
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    print("\n" + Fore.CYAN + "--- DANH SÁCH NGƯỜI CHƠI ---")
    for idx, p in enumerate(records, start=1):
        # Định nghĩa trạng thái sức khỏe theo mốc HP
        if p["hp"] <= 0:
            status = "Đã gục ngã"
        elif p["hp"] < 50:
            status = "Nguy hiểm"
        elif p["hp"] < 100:
            status = "Ổn định"
        else:
            status = "Sung sức"

        print(f"{idx}. Mã: {p['player_id']} | Tên: {p['name']:<18} | "
              f"HP: {p['hp']:<3} | Mana: {p['mana']:<2} | "
              f"Gold: {p['gold']:<4} | Level: {p['level']} | Trạng thái: {status}")
    print(Fore.CYAN + "------------------------------")


def show_leaderboard(records: list) -> None:
    """Chức năng 5: Xem bảng xếp hạng người chơi (Không làm thay đổi thứ tự mảng gốc)."""
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    print("\n" + Fore.YELLOW + Style.BRIGHT + "--- BẢNG XẾP HẠNG NGƯỜI CHƠI ---")
    
    # Sắp xếp đa tiêu chí: Giảm dần Level -> Giảm dần Gold -> Giảm dần HP.
    # Dấu trừ (-) trước thuộc tính biểu đạt thứ tự sắp xếp giảm dần (Descending)
    sorted_players = sorted(
        records, 
        key=lambda player: (-player["level"], -player["gold"], -player["hp"])
    )

    for idx, p in enumerate(sorted_players, start=1):
        print(f"{idx}. {p['name']:<18} | Level: {p['level']} | Gold: {p['gold']:<4} | HP: {p['hp']}")
    print(Fore.YELLOW + "--------------------------------")