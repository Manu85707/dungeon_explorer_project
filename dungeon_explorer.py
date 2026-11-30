def start_menu():
    print("===== DUNGEON EXPLORER =====")
    print("1. New Game")
    print("2. Load Game")
    print("3. Exit")
    choice = input("Enter your choice: ")
    print()
    name = input("Enter your name: ")
    print(f"Welcome to Dungeon Explorer, {name}!")
    print("You must survive 10 rooms to escape!")
    return name

def main_menu(name, health, gold, room):
    print("===== MAIN MENU =====")
    print(f"Player: {name}")
    print(f"Health: {health}")
    print(f"Gold: {gold}")
    print(f"Rooms Explored: {room}")
    print("1. Explore Next Room")
    print("2. View Inventory")
    print("3. Use Healing Potion")
    print("4. Save Game")
    print("5. Quit Game")
    choice = input("Enter your choice: ")



def main():
    start_up = start_menu()
    health = 100
    gold = 0
    room = "0 / 10"
    main_menu(start_up, health, gold, room)



if __name__ == "__main__":
    main()
