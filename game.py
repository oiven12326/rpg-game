# rpg only text game
import random
import time
from items import items
import os 

#entitys + bosses dnd monser buch inspo
normal_mobs = [
    {"name": "mini Spider", "hp": " 25", "damage": "2"},
    {"name": "Goblin", "hp": "30", "damage": "3"},
    {"name": "Zombie", "hp": "50", "damage": "5"},
    {"name": "Skeleton", "hp": "75", "damage": "6"},
    {"name": "", "hp": "", "damage": ""},
    {"name": "", "hp": "", "damage": ""},
    {"name": "", "hp": "", "damage": ""},
    {"name": "", "hp": "", "damage": ""},
]

bosses = [
    {"name": "The Lich", "hp": "", "damage": ""},
    {"name": "Nekromancer King", "hp": "", "damage": ""},
    {"name": "The Ancient Dragon", "hp": "", "damage": ""},
]

# Weapons and items
swords = [
# wooden swords
{"name": "old wooden sword", "damage": "3"},
{"name": "wooden sword", "damage": "5"},
{"name": "perfect wooden sword", "damage": "8"},

# stone swords
{"name": "old stone sword", "damage": "12"},
{"name": "stone sword", "damage": "15"},
{"name": "perfect stone sword", "damage": "18"},

# iron swords
{"name": "rusty iron sword", "damage": "21"},
{"name": "iron sword", "damage": "23"},
{"name": "perfect iron sword", "damage": "26"},

# steel swords
{"name": "damaged steel sword", "damage": "28"},
{"name": "steel sword", "damage": "30"},
{"name": "perfect steel sword", "damage": "32"},

# diamond swords
{"name": "damaged damaged diamond sword", "damage": "35"},
{"name": "diamond sword", "damage": "37"},
{"name": "perfect diamond sword", "damage": "40"},

# legendary swords 
{"name": "heros sword", "damage": "50"},
{"name": "the legendary sword", "damage": "100"},
]


magic = [
    {"name": "", "damage": ""},
]

bows = [
    {"name": "", "damage": ""},
]



def startGame():
    print("Game started")
    time.sleep(1.5)

    print("Dungeon => get out")
    
    while True:
        rawActions = input(
            f""
            f"[r] Look around \n"
            f"[f] Interact \n"
            f"[e] Open inventory \n"
            f"[x] skip \n"
            f"Choose an action: ")
        
        actions = rawActions.lower()

        if actions == "r":
            os.system("cls")
            if chestHandling() is None:
                break
            
        elif actions == "f":
            os.system("cls")
            found = interact()
            if found == None:
                return
            else:
                print(found)
                time.sleep(3)
                os.system("cls")
                

    #------------------------------------------------------------------------------------------------        inventory
        elif actions == "e":
            print("You opened your inventory.")
            break
    #------------------------------------------------------------------------------------------------        skip
        elif actions == "g":
            print("You skiped those options")
            break
    #------------------------------------------------------------------------------------------------        invalid input
        else:
            print("Invalid input. Try again")
    #________________________________________________________________________________________________


def interact():
    print("You try to interact with something.")
    time.sleep(1.5)
            
    chance = random.randint(1, 100)
    
    if chance >= 80:
        print("You found nothing.")
        return None
    
    elif chance <= 99:
        print("You found an item!")
        return "Item"
    
    else:
        print("You found a Tresure!")
        return "Tresure"
    
def chestHandling():
    print("You are looking for something in the room")
    time.sleep(1.5)
            
    chance = random.randint(1, 100)
    
    if chance <= 70:
        print("You found nothing.")
        return None
    
    elif chance <= 95:
        print("You found an item!")
        found_sword = random.choice(items)
    
        print(found_sword["name"])
        print(found_sword["buffs"])
        return found_sword
            
    else:
        print("You found a chest!")
        return None

startGame()
