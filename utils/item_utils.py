import random
from utils.player_utils import find_player

def open_treasure_chest(records: list) -> None:
    """Chức năng 2: Mở rương báu ngẫu nhiên (Sử dụng module chuẩn random)."""
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    print("\n--- MỞ RƯƠNG BÁU NGẪU NHIÊN ---")
    p_id = input("Nhập mã người chơi mở rương: ")
    player = find_player(records, p_id)

    if not player:
        print("Không tìm thấy người chơi!")
        return

    rewards = ["Potion", "Iron Sword", "Magic Scroll", "100 Gold", "Mana Stone"]
    gift = random.choice(rewards)

    print(f">> Người chơi {player['name']} đã mở rương!")
    print(f">> Phần thưởng nhận được: {gift}")

    if gift == "100 Gold":
        player["gold"] += 100
        print(f">> Đã cộng 100 vàng vào tài khoản. Số vàng hiện tại: {player['gold']}")
    else:
        player["inventory"].append(gift)
        print(f">> Đã thêm {gift} vào túi đồ.")


def buy_item(records: list) -> None:
    """Chức năng 3: Mua vật phẩm trong cửa hàng (Bẫy dữ liệu 3 & 4)."""
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    shop_items = {
        "Potion": 50,
        "Iron Sword": 200,
        "Magic Book": 300,
        "Mana Stone": 150
    }

    print("\n--- CỬA HÀNG VẬT PHẨM ---")
    for item, price in shop_items.items():
        print(f"- {item:<12}: {price} Gold")
    print("-" * 25)

    p_id = input("Nhập mã người chơi: ")
    player = find_player(records, p_id)

    if not player:
        print("Không tìm thấy người chơi!")
        return

    item_name = input("Nhập tên vật phẩm muốn mua: ").strip()

    # Bẫy 3: Vật phẩm không tồn tại trong cửa hàng
    if item_name not in shop_items:
        print("Vật phẩm không tồn tại trong cửa hàng!")
        return

    item_cost = shop_items[item_name]

    # Bẫy 4: Không đủ vàng
    if player["gold"] < item_cost:
        print("Không đủ vàng để mua vật phẩm này!")
        return

    # Xử lý giao dịch hợp lệ
    player["gold"] -= item_cost
    player["inventory"].append(item_name)
    print(f">> Mua thành công {item_name}!")
    print(f">> Số vàng còn lại: {player['gold']}")