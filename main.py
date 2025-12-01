from gs_utilities import create_english_list, play_sound, print_clear
import poke_api
import random

POKEMON="Pok\u00e9mon"

def introduce_pokemon(pokemon_name: str = ""):
    pokemon = poke_api.get_pokemon(pokemon_name)
    pokemon_name_uppercase = pokemon_name.capitalize()
    if not pokemon:
        print(f"{pokemon_name_uppercase} was not found!")
        return

    pokemon_cry = poke_api.load_cry(pokemon)

    games = pokemon["game_indices"]
    abilities = pokemon["abilities"]

    games_message = f"I haven't been in any {POKEMON} games."
    abilities_message = "I don't have any starter abilities."

    if len(games) > 0:
        random_game = random.choice(games)
        random_game_name = random_game["version"]["name"].capitalize()
        games_message = f"I have been in {len(games)} {POKEMON} games, including Pok\u00e9mon {random_game_name}."

    if len(abilities) > 0:
        abilities_list = [ability["ability"]["name"] for ability in abilities]
        abilities_english_list = create_english_list(abilities_list)
        ability_is_are = "ability is" if len(abilities_list) == 1 else "abilities are"
        abilities_message = f"My starter {ability_is_are} {abilities_english_list}!"

    message = f"Hello! My name is {pokemon_name_uppercase}! {games_message} {abilities_message}"

    print_clear()
    print(f"{message}")
    if not pokemon_cry:
        return

    print("\nListen to my cry!")
    play_sound(pokemon_cry,volume=50)

def main():
    introduce_pokemon("zekrom")
    
if __name__ == "__main__":
    main()