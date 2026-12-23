
# =====================================
# RPG ONLY TEXT GAME
# =====================================

import random
import time
import os

# =====================================
# FUNCTIONS
# =====================================

def clear_console():
    os.system("cls" if os.name == "nt" else "clear")


# =====================================
# ENTITIES + BOSSES
# DND MONSTER BOOK INSPO
# =====================================

normal_mobs = [
    {"name": "mini Spider", "hp": 25, "damage": 2},
    {"name": "Goblin", "hp": 30, "damage": 3},
    {"name": "Zombie", "hp": 50, "damage": 5},
    {"name": "Skeleton", "hp": 75, "damage": 6},
    {"name": "", "hp": "", "damage": ""},
]

bosses = [
    {"name": "The Lich", "hp": "", "damage": ""},
    {"name": "Nekromancer King", "hp": "", "damage": ""},
    {"name": "The Ancient Dragon", "hp": "", "damage": ""},
]


# =====================================
# WEAPONS AND ITEMS
# =====================================

swords = [

    # Wooden swords
    {"name": "old wooden sword", "damage": 3},
    {"name": "wooden sword", "damage": 5},
    {"name": "perfect wooden sword", "damage": 8},

    # Stone swords
    {"name": "old stone sword", "damage": 12},
    {"name": "stone sword", "damage": 15},
    {"name": "perfect stone sword", "damage": 18},

    # Iron swords
    {"name": "rusty iron sword", "damage": 21},
    {"name": "iron sword", "damage": 23},
    {"name": "perfect iron sword", "damage": 26},

    # Steel swords
    {"name": "damaged steel sword", "damage": 28},
    {"name": "steel sword", "damage": 30},
    {"name": "perfect steel sword", "damage": 32},

    # Diamond swords
    {"name": "damaged diamond sword", "damage": 35},
    {"name": "diamond sword", "damage": 37},
    {"name": "perfect diamond sword", "damage": 40},

    # Legendary swords
    {"name": "heros sword", "damage": 50},
    {"name": "the legendary sword", "damage": 100},
]


magic = [
    {"name": "", "damage": ""},
]


bows = [
    {"name": "", "damage": ""},
]


items = [
    {"name": "small heal potion", "buffs": "heals 10"},
    {"name": "normal heal potion", "buffs": "heals 25"},
    {"name": "large heal potion", "buffs": "heals 50"},
    {"name": "giant heal potion", "buffs": "heals 100"},
    {"name": "universal heal potion", "buffs": "heals everything"},
    {"name": "weak strength potion", "buffs": "gain +5 damage"},
    {"name": "normal strength potion", "buffs": "gain +10 damage"},
    {"name": "strong strength potion", "buffs": "gain +20 damage"},
]


# =====================================
# PLAYER
# =====================================

player_hp = 100


# =====================================
# INVENTORY
# =====================================

inventory = []


# =====================================
# START GAME + STORY
# =====================================

print("Game started")
time.sleep(1.5)

print("Dungeon => Get out")


# =====================================
# MAIN GAME LOOP
# =====================================

while True:

    clear_console()

    actions = input("""
    [r] Look around
    [f] Interact
    [e] Open inventory
    [x] Exit game

    Choose an action:
    """).lower()


    # Look around

    if actions == "r":

        print("You are looking for something in the room")
        time.sleep(1.5)

        chance = random.randint(1, 100)

        if chance <= 70:
            print("You found nothing.")
            time.sleep(1.5)

        elif chance <= 95:
            print("You found an item!")

            found_item = random.choice(items)

            print(found_item["name"])
            print(found_item["buffs"])

            inventory.append(found_item)

            time.sleep(1.5)

        else:
            print("You found a chest!")
            time.sleep(1.5)


    # Interaction

    elif actions == "f":

        print("You try to interact with something.")
        time.sleep(1.5)

        chance = random.randint(1, 100)

        if chance <= 80:
            print("You found nothing.")
            time.sleep(1.5)

        elif chance <= 99:
            print("You found an item!")

            found_item = random.choice(items)

            print(found_item["name"])
            print(found_item["buffs"])

            inventory.append(found_item)

            time.sleep(1.5)

        else:
            print("You found a treasure!")
            time.sleep(1.5)

   

    # Inventory

    elif actions == "e":

        clear_console()

        print("\n--- INVENTORY ---")

        if not inventory:
            print("Your inventory is empty.")

        else:
            item_counts = {}

            for item in inventory:
                name = item["name"]

                if name in item_counts:
                    item_counts[name]["amount"] += 1

                else:
                    item_counts[name] = {
                        "amount": 1,
                        "buffs": item["buffs"]
                    }

            for name, data in item_counts.items():
                print(f"{data['amount']}x {name} - {data['buffs']}")

        input("\nPress Enter to return to the menu...")


    # Exit game

    elif actions == "x":

        print("You left the dungeon.")
        time.sleep(1.5)
        clear_console()
        break


    # Invalid input

    else:

        print("Invalid input. Try again.")
        time.sleep(1.5)


# =====================================
# COMBAT ACTIONS
# =====================================

# attack
# flee
# block
# inventory
# use item
