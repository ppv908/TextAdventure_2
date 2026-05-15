from random import randint, choice
class Game_Element:
    def __init__(self, name):
        self.name = name
        self.exist = True

class Weapon(Game_Element):
    def __init__(self, name, damage_range):
        super().__init__(name) #runs the basic attributes in game element before adding the unique attributes from the weapon class as well
        self.damage_range = damage_range

    def attack(self):
        return randint(*self.damage_range)

#weapons    
weapons = [
    Weapon("Pipe Wrench", (2, 5)),
    Weapon("Laser Cutter", (4, 8)),
    Weapon("Prototype Rail Pistol", (6, 12))
]

class Enemy(Game_Element):
    def __init__(self, enemy_name, health, damage_range):
        super().__init__(enemy_name)
        self.health = health 
        self.damage_range = damage_range

    def attack(self):
        return randint(*self.damage_range)

#random_enemy function takes on the parameters: enemy_name, health progress value, and possible random damage values as 3rd parameter   
def random_enemy():
    enemy_types = [
            ("Mutated Drone", 10, (1, 4)),
            ("Scavenger Raider", 12, (1, 3)),
            ("Bio‑Engineered Brute", 20, (1, 3))
    ]
    enemy_name, health, damage_range = choice(enemy_types)
    return Enemy(enemy_name, health, damage_range)
    
class Player(Game_Element):
    def __init__(self, player_name,):
        super().__init__(player_name)
        self.player_health = 25
        self.player_weapon = Weapon("Fists", (1, 8))

    def is_alive(self):
        return self.player_health > 0
    
class Location(Game_Element):
    def __init__(self, location_name, description,exits, has_enemy=True, has_loot=True):
        super().__init__(location_name)
        self.exits = exits  # NEW: list of connected locations
        self.description = description
        self.has_enemy = has_enemy
        self.has_loot = has_loot
        self.enemy = random_enemy() if has_enemy else None
        self.loot = choice(weapons) if has_loot else None

#locations
station_map = {
    "Cell Block A": Location(
        "Cell Block A",
        "Sparks fly from broken conduits.",
        exits=["Maintenance Tunnel"]
    ),

    "Maintenance Tunnel": Location(
        "Maintenance Tunnel",
        "Dark and cramped.",
        exits=["Cell Block A", "Armory", "Observation Deck"],
        has_enemy=True
    ),

    "Armory": Location(
        "Armory",
        "Weapon lockers line the walls.",
        exits=["Maintenance Tunnel"],
        has_enemy=False
    ),

    "Observation Deck": Location(
        "Observation Deck",
        "Glass cracked from impacts.",
        exits=["Maintenance Tunnel", "Escape Pod Bay"]
    ),

    "Escape Pod Bay": Location(
        "Escape Pod Bay",
        "The final stretch.",
        exits=[],
        
        

    )
}

#combat system
def combat(player, enemy):
    print(f"\nA {enemy.name} attacks you!")

    while player.is_alive() and enemy.health > 0:

        input("Press Enter to attack...")
        print("")

        enemy_hit = player.player_weapon.attack()
        enemy.health -= enemy_hit
        print(f"You hit the {enemy.name} for {enemy_hit} damage!")

        if enemy.health <= 0:
            print(f"The {enemy.name} is dead! Yay!!!")
            return True
        
        player_hit = enemy.attack()
        player.player_health -= player_hit
        print(f"The {enemy.name} hits you for {player_hit} damage. Your health: {player.player_health}")

    return player.is_alive()

#loots
def loot_location(player, location):
    if location.loot:
        print(f"You found a {location.loot.name}!")
        player.weapon = location.loot
        location.loot = None

#------------main code------------#

def play_game():
    player = Player("Warden")
    current_location = "Cell Block A"
    
    print("                      ---- WELCOME TO DEEP SPACE PRISON ESCAPE ----                              ")
    print("")
    print("You are a Warden in a deep space prison station. The power has failed and the Inmates are loose. " \
    "You must reach the Escape Pod, but you'll need a weapon and better gear to survive the encounters.")

    while current_location != "Escape Pod Bay" and player.is_alive():
        location = station_map[current_location]
        print(f"\nYou enter {location.name}: {location.description}") 

        # 1. MOVEMENT FIRST
        print("\nYou must choose an exit. Standing still is  not an option!")
        print("")
        for i, exit_name in enumerate(location.exits, 1):
            print(f"{i}. {exit_name}")
        print("")

        choice = input("Exit number :")

        if choice.isdigit():
            choice = int(choice)
            if 1 <= choice <= len(location.exits):
                current_location = location.exits[choice - 1]
            else:
                print("Invalid number.")
                continue
        else:
            print("Please enter a number.")
            continue

        # 2. THEN COMBAT
        if location.has_enemy and location.enemy:
            if not combat(player, location.enemy):
                print("Oh dear, you died in the darkness of the station. Nice knowing you though...")
                return
            location.enemy = None

        # 3. THEN LOOT
        if location.has_loot:
            loot_location(player, location)

    if current_location == "Escape Pod Bay":
        print("You survived (unfortunately :-))")


play_game()





