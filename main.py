# Thực thi các hình thức Import nâng cao đa dạng theo yêu cầu
from data.players import player_records
import utils.item_utils as item_actions
from utils.battle_utils import fight_monster
from reports.dungeon_report import display_players, show_leaderboard

def main():
    while True:
        print("\n===== RIKKEI DUNGEON - PYTHON MODULE ADVENTURE =====")
        print(" 1. Hiển thị danh sách người chơi")
        print(" 2. Mở rương báu ngẫu nhiên")
        print(" 3. Mua vật phẩm trong cửa hàng")
        print(" 4. Chiến đấu với quái vật")
        print(" 5. Xem bảng xếp hạng người chơi")
        print(" 6. Thoát chương trình")
        print("====================================================")
        
        try:
            choice = int(input("Chọn chức năng (1-6): "))
        except ValueError:
            print("Lỗi: Vui lòng nhập vào một số nguyên từ 1 đến 6!")
            continue

        if choice == 1:
            display_players(player_records)
        elif choice == 2:
            item_actions.open_treasure_chest(player_records)
        elif choice == 3:
            item_actions.buy_item(player_records)
        elif choice == 4:
            fight_monster(player_records)
        elif choice == 5:
            show_leaderboard(player_records)
        elif choice == 6:
            print("\nCảm ơn bạn đã tham gia Rikkei Dungeon!")
            break
        else:
            print("Lựa chọn không nằm trong danh mục menu. Vui lòng chọn lại từ 1 đến 6.")

if __name__ == "__main__":
    main()