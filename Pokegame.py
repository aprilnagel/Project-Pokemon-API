import random
from pokeapibase import get_pokemon_data


class Player:
    def __init__(self, name):
        self.name = name
        self.collection = []

    def add_pokemon(self, pokemon):
        self.collection.append(pokemon)
        print(f"{pokemon.name} added to {self.name}'s collection!")

    def remove_pokemon(self, index):
        return self.collection.pop(index)

    def show_collection(self):
        if not self.collection:
            print("Your collection is empty.")
            return

        print("\nYour Pokémon Collection")
        print("-" * 50)
        print(f"{'No.':<5}{'Name':<15}{'Type':<12}{'HP':<6}{'ATK':<6}")
        print("-" * 50)

        for i, p in enumerate(self.collection, start=1):
            print(f"{i:<5}{p.name:<15}{p.type:<12}{p.hp:<6}{p.attack:<6}")

        print("-" * 50)
        
        
class Pokemon:
    def __init__(self, name, pokemon_id, hp, attack, type, sprite):
        self.name = name
        self.id = pokemon_id
        self.hp = hp
        self.attack = attack
        self.type = type
        self.sprite = sprite

    def info(self):
        return (
            f"{self.name} (ID: {self.id})\n"
            f"   HP: {self.hp}\n"
            f"   Attack: {self.attack}\n"
            f"   Type: {self.type}\n"
            f"   Sprite: {self.sprite}"
        )


class PokemonGame:
    def __init__(self, player):
        self.player = player
        self.wild_pokemon = None

    # _______________GO HUNTING_______________
   
    def go_hunting(self):
        print("\nYou go hunting for Pokemon...\n")

        pokemon_id = random.randint(1, 151)
        data = get_pokemon_data(pokemon_id)

        if not data:
            print("Failed to fetch Pokémon data. Try again.")
            return

        wild = Pokemon(
            name=data["name"],
            pokemon_id=data["id"],
            hp=data["stats"]["hp"],
            attack=data["stats"]["attack"],
            type=data["type"],
            sprite=data["sprite"]
        )

        self.wild_pokemon = wild

        print(f"A wild {wild.name} appeared!")
        print(wild.info())

        print("\n1. Try to catch")
        print("2. Flee")

        choice = input("\nWhat do you want to do? ")

        if choice == "1":
            self.try_catch_pokemon()
        elif choice == "2":
            print(f"You fled from {wild.name}!")
            self.wild_pokemon = None
        else:
            print("Invalid choice. The Pokémon ran away!")
            self.wild_pokemon = None

    #_____________TRY TO CATCH RANDOM POKEMON_______________
    
    def try_catch_pokemon(self):
        if not self.wild_pokemon:
            print("There is no wild Pokémon to catch!")
            return

        pokemon = self.wild_pokemon

        print("\nYou throw a Pokéball...")
        catch_rate = 0.25
        roll = random.random()

        print(f"Catch rate: {catch_rate * 100:.1f}%")

        if roll <= catch_rate:
            print(f"Gotcha! {pokemon.name} was caught!")
            self.player.add_pokemon(pokemon)
            self.wild_pokemon = None
        else:
            print(f"Oh no! {pokemon.name} broke free!")
            print(f"{pokemon.name} ran away!")
            self.wild_pokemon = None

    #_____________REMOVE POKEMON FROM COLLECTION_______________
    
    def remove_pokemon_menu(self):
        print("\nYour Pokémon Collection:")
        self.player.show_collection()

        if len(self.player.collection) == 0:
            print("You have no Pokémon to remove.")
            return

        try:
            choice = int(input("\nEnter the number of the Pokémon to remove: "))
            index = choice - 1

            if index < 0 or index >= len(self.player.collection):
                print("Invalid choice. No Pokémon removed.")
                return

            removed = self.player.remove_pokemon(index)
            print(f"{removed.name} has been removed from your collection.")

        except ValueError:
            print("Invalid input. Please enter a number.")

#_____________MAIN GAME LOOP_______________
def main():
    print("Welcome to Pokemon CLI Adventure!")
    name = input("What's your name, trainer? ")

    player = Player(name)
    game = PokemonGame(player)

    while True:
        print(f"\n=== Pokemon Adventure - {player.name} ===")
        print("1. Go hunting (find wild Pokemon)")
        print("2. View your collection")
        print("3. Remove Pokemon from collection")
        print("4. Quit game")

        choice = input("\nWhat would you like to do? ")

        if choice == "1":
            game.go_hunting()
        elif choice == "2":
            player.show_collection()
        elif choice == "3":
            game.remove_pokemon_menu()
        elif choice == "4":
            print("Goodbye, trainer!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()