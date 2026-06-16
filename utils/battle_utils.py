import random
from utils.player_utils import find_player

def fight_monster(records: list) -> None:
    """Chức năng 4: Chiến đấu với quái vật (Bẫy dữ liệu 5)."""
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    print("\n--- CHIẾN ĐẤU VỚI QUÁI VẬT ---")
    p_id = input("Nhập mã người chơi chiến đấu: ")
    player = find_player(records, p_id)

    if not player:
        print("Không tìm thấy người chơi!")
        return

    # Bẫy 5: Người chơi đã gục ngã không được phép tham chiến
    if player["hp"] <= 0:
        print("Người chơi đã gục ngã, không thể tiếp tục chiến đấu!")
        return

    monsters = [
        {"name": "Bug Python", "damage": 20, "reward_gold": 100},
        {"name": "Import Error", "damage": 35, "reward_gold": 150},
        {"name": "Module Not Found", "damage": 50, "reward_gold": 250}
    ]

    monster = random.choice(monsters)
    print(f">> Quái vật xuất hiện: {monster['name']}")
    
    # Tính toán thiệt hại HP
    player["hp"] -= monster["damage"]
    print(f">> {player['name']} bị mất {monster['damage']} HP.")

    # Biện luận kết quả sau trận đấu
    if player["hp"] > 0:
        player["gold"] += monster["reward_gold"]
        print(">> Chiến thắng! Bạn nhận được {} vàng.".format(monster["reward_gold"]))
        print(f">> HP còn lại: {player['hp']}")
    else:
        player["hp"] = 0  # Quy chuẩn về số 0 cố định
        print(f">> Bạn đã bị gục ngã trước sức mạnh của {monster['name']}!")