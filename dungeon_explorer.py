import random, pickle, os

def start_menu():                        #Start up menu. Asks the user whether they want to load a previous game, start a new game, or exit.
    print("===== DUNGEON EXPLORER =====")
    print("1. New Game")
    print("2. Load Game")
    print("3. Exit")
    choice = input("Enter your choice: ")
    return choice

def save_game(player):                   #Saves player's info, from dictionary, into a binary file.
    with open("dungeon_save.dat", "wb") as file:
        pickle.dump(player, file)
    print("Your game was saved successfully!")
    print()

def load_game():                         #Loads player's info from previously saved binary file. Only one save can be done at a time.
    if not os.path.exists("dungeon_save.dat"):
        print("No saved game found.")
        return None
    with open("dungeon_save.dat", "rb") as file:
        player = pickle.load(file)
    print(f"Welcome back, {player["name"]}")
    print()
    return player

def player_info():                      #Asks player for their name and saves player's stats into dictionary (name, health, gold, rooms explored, and inventory).
    name = input("Enter your name: ")
    player = {"name": name, "health": 100, "gold": 0, "rooms_explored": 0, "inventory": []}
    print(f"Welcome to Dungeon Explorer, {player["name"]}!")
    print("You must survive 10 rooms to escape!")
    return player

def view_inventory(player):            #Shows how many healing potions the player has in their inventory.
    print("===== INVENTORY =====")
    if len(player["inventory"]) == 0:
        print("Your inventory is empty")
    else:
        for i, item in enumerate(player["inventory"], start = 1):
            print(f"{i}. {item}")
        print(f"Total Items: {len(player["inventory"])}")
    print()
        
def explore_room(player):              #Randomly decides which type of encounter the player will have when they choose to explore rooms.
    print("You enter the next room...")
    roll = random.randint(1, 10)
    if roll <= 4:
        monster_encounter(player)
    elif roll <= 7:
        treasure_encounter(player)
    elif roll <= 9:
        healing_encounter(player)
    else:
        empty_room()
    if player["health"] > 0:
        player["rooms_explored"] += 1

def treasure_encounter(player):      #An encounter that randomly chooses how much gold the player has "found" between 10 and 30.
    treasure = random.randint(10, 30)
    player["gold"] += treasure
    print("You discovered a treasure chest!")
    print(f"You found {treasure} gold!")
    print(f"Total Gold: {player["gold"]}")

def healing_encounter(player):       #An encounter that adds a healing potion into the player's inventory.
    player["inventory"].append("Healing Potion")
    print("You discovered a Healing Potion!")
    print("The potion has been added to your inventory.")

def use_potion(player):              #Player can choose to use a healing potion if their health is too low.
    old_health = player["health"]
    if len(player["inventory"]) == 0:
        print("There are no Healing Potions in your inventory.")
    else:
        player["health"] += 25
        player["inventory"].remove("Healing Potion")
        if player["health"] > 100:
            player["health"] = 100
        restored = player["health"] - old_health
        print("You used a Healing Potion!")
        print(f"Health restored: {restored}")
        print(f"Current Health: {player["health"]}")
        print(f"Healing Potions Remaining: {len(player["inventory"])}")
        print()

def empty_room():                     #Another encounter. Nothing happens, player moves on.
    print("You enter a dark, empty room.")
    print("There is nothing here.")

def monster_encounter(player):        #Monster encounter. Randomly picks between 3 monsters, each of them has different health, minimum damage, and maximum damage. Player can choose to attack or escape.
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

def show_final_stats(player, won):                #Shows final stats once the game is over. Display's "congratulations" if the player wins, or "Game over" if the player looses.
    print("================================")
    if won:
        print("       CONGRATULATIONS!")
    else:
        print("          GAME OVER")
    print("================================")
    if won:
        print(f"{player["name"]} has escaped the dungeon!")
    else:
        print(f"{player["name"]} has fallen in the dungeon.")
    print(f"Rooms Explored: {player["rooms_explored"]}")
    print(f"Remaining Health: {player["health"]}")
    print(f"Total Gold: {player["gold"]}")
    if won:
        print("You Win!")
    else:
        print("You Lose!")
    print()

def game_loop(player):                        #Shows main menu and carries out the player's choice until the game is over.             
    while True:
        choice = main_menu(player)
        print()
        if choice == "1":
            explore_room(player)
            print()
            if player["health"] <= 0:
                show_final_stats(player, False)
                break
            if player["rooms_explored"] >= 10:
                show_final_stats(player, True)
                break
        elif choice == "2":
            view_inventory(player)
        elif choice == "3":
            use_potion(player)
        elif choice == "4":
            save_game(player)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")   

def main_menu(player):                       #Secondary menu that shows up over and over throughout the game.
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
    while True:
        choice = start_menu()
        print()
        if choice == "1":
            player = player_info()
            print()
            game_loop(player)
        elif choice == "2":
            player = load_game()
            if player != None:
                game_loop(player)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
