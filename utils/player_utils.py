def find_player(records: list, player_id: str) -> dict or None:
    """Hàm phụ trợ tìm kiếm người chơi và chuẩn hóa chuỗi đầu vào (Bẫy 1)."""
    clean_id = player_id.strip().upper()
    for player in records:
        if player["player_id"] == clean_id:
            return player
    return None