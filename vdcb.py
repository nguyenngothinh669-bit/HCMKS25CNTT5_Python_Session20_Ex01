# Dữ liệu thống kê giải đấu (Tên tuyển thủ, Kills, Deaths, Assists)
tournament_data = [
    ("Faker", "10", "2", "8"),       # Tuyển thủ 1: Dữ liệu chuẩn
    ("ShowMaker", "15", "0", "10"),  # Tuyển thủ 2: Deaths = 0 (Perfect Game)
    ("Chovy", "12", "ba", "5"),      # Tuyển thủ 3: Lỗi định dạng API ('ba')
    ("Knight", "8", "1", "12")        # Tuyển thủ 4: Thêm vào để chứng minh hệ thống không bị sập
]

def calculate_kda(kills: int, deaths: int, assists: int) -> float:
    """
    Hàm chuyên biệt để tính toán chỉ số KDA.
    Ném ra ZeroDivisionError nếu deaths = 0 để hàm gọi xử lý logic 'Perfect Game'.
    """
    if deaths == 0:
        raise ZeroDivisionError
    return (kills + assists) / deaths

def process_tournament_kda(player_list: list):
    """
    Hàm chính duyệt danh sách tuyển thủ, ép kiểu, gọi hàm tính toán và hiển thị kết quả.
    """
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player_record in player_list:
        player_name = player_record[0]
        
        try:
            kills = int(player_record[1])
            deaths = int(player_record[2])
            assists = int(player_record[3])
            
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {player_name} có chỉ số KDA là: {kda:.1f}")
            
        except ZeroDivisionError:
            print(f"{player_name}: KDA Hoàn hảo (Perfect Game)!")
            continue
            
        except ValueError:
        
            print(f"{player_name}: Lỗi dữ liệu không hợp lệ!")
            continue

if __name__ == "__main__":
    process_tournament_kda(tournament_data)