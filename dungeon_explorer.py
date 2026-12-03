
def start_menu():
    print("===== DUNGEON EXPLORER =====")
    print("1. New Game")
    print("2. Load Game")
    print("3. Exit")
    choice = input("Enter your choice: ")
    return choice

def main_menu(player):
    print("===== MAIN MENU =====")
    print(f"Player: {player["name"]}")
    print(f"Health: {player["health"]}")
    print(f"Gold: {player["gold"]}")
    print(f"Rooms Explored: {player["rooms_explored"]} / 10")
    print("1. Explore Next Room")
    print("2. View Inventory")
    print("3. Use Healing Potion")
    print("4. Save Game")
    print("5. Quit Game")
    choice = input("Enter your choice: ")
    return choice



def main():
    start_up = start_menu()
    health = 100
    gold = 0
    room = "0 / 10"
    main_menu(start_up, health, gold, room)



if __name__ == "__main__":
    main()
