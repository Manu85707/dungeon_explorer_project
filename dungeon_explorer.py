
def start_menu():
    print("===== DUNGEON EXPLORER =====")
    print("1. New Game")
    print("2. Load Game")
    print("3. Exit")
    choice = input("Enter your choice: ")
    return choice

def player_info():
    name = input("Enter your name: ")
    player = {"name": name, "health": 100, "gold": 0, "rooms_explored": 0, "inventory": []}
    print(f"Welcome to Dungeon Explorer, {player["name"]}!")
    print("You must survive 10 rooms to escape!")
    return player

def treasure_encounter(player):
    treasure = random.randint(10, 30)
    player["gold"] += treasure
    print("You discovered a treasure chest!")
    print(f"You found {treasure} gold!")
    print(f"Total Gold: {player["gold"]}")

def healing_encounter(player):
    player["inventory"].append("Healing Potion")
    print("You discovered a Healing Potion!")
    print("The potion has been added to your inventory.")

def empty_room():
    print("You enter a dark, empty room.")
    print("There is nothing here.")

def monster_encounter(player):
    monsters = [
        {"name": "Goblin", "health": 20, "min_damage": 3, "max_damage": 8},
        {"name": "Skeleton", "health": 30, "min_damage": 5, "max_damage": 10},
        {"name": "Orc", "health": 40, "min_damage": 7, "max_damage": 12}]
    monster = random.choice(monsters)
    print(f"A {monster["name"]} appears!")
    print(f"Your Health: {player["health"]}")
    print(f"{monster["name"]} Health: {monster["health"]}")
    while player["health"] > 0 and monster["health"] > 0:
        print("1. Attack")
        print("2. Run Away")
        choice = input("Enter Choice: ")
        print()
        if choice == "1":
            player_damage = random.randint(8, 15)
            monster["health"] -= player_damage
            if monster["health"] < 0:
                monster["health"] = 0
            print(f"You attacked the {monster["name"]} for {player_damage} damage!")
            if monster["health"] == 0:
                print(f"The {monster["name"]} has been defeated!")
                player["gold"] += 10
                print("You earned 10 gold!")
            else:
                print(f"{monster["name"]} Health: {monster["health"]}")
                monster_damage = random.randint(monster["min_damage"], monster["max_damage"])
                player["health"] -= monster_damage
                if player["health"] < 0:
                    player["health"] = 0
                print(f"The {monster["name"]} attacks you for {monster_damage} damage!")
                print(f"Your Health: {player["health"]}")
        elif choice == "2":
            escaping = random.randint(1, 10)
            if escaping <=5:
                print(f"You successfully escaped the {monster["name"]}!")
                break
            else:
                print("You failed to escape!")
                monster_damage = random.randint(monster["min_damage"], monster["max_damage"])
                player["health"] -= monster_damage
                if player["health"] < 0:
                    player["health"] = 0
                print(f"The {monster["name"]} attacks you for {monster_damage} damage!")
                print(f"Your Health: {player["health"]}")
        else:
            print("Invalid choice, please try again.")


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
