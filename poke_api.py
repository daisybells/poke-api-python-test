import requests 
import json
import random


api_url = "https://pokeapi.co/api/v2"
cry_cache_path = "./sound/cry.wav"

def get_random_pokemon() -> None|str:
    MAX_COUNT = 1327

    uri_path = f"pokemon?limit=1&offset={random.randint(0, MAX_COUNT)}"

    contents_json = fetch_poke_api(uri_path)
    if not contents_json:
        return None
    return contents_json["results"][0]["name"]

def get_all_pokemon() -> None|list[str]:
    uri_path = "pokemon?limit=100000&offset=0"
    contents_json = fetch_poke_api(uri_path)
    if not contents_json:
        return None

    all_pokemon_names = [pokemon["name"] for pokemon in contents_json["results"]]
    return all_pokemon_names


def load_cry(pokemon: dict, legacy:bool=False, write_file:bool=False) -> str|bytes|None:
    cry_type = "legacy" if legacy else "latest"
    cry_uri = pokemon["cries"][cry_type]

    if not cry_uri:
        return None

    response = requests.get(cry_uri)
    if not response.ok:
        print(f"Error code {response.status_code}: error loading file.")
        return None
    cry_bytes = response.content

    if not write_file:
        return cry_bytes

    with open(cry_cache_path, "wb") as sound_file:
        sound_file.write(cry_bytes)

    return cry_cache_path

def get_pokemon(pokemon_name: str) -> None|dict:
    uri_path = f"pokemon/{pokemon_name}"
    return fetch_poke_api(uri_path)

def fetch_poke_api(uri_path: str) -> None|dict:
    full_uri = f"{api_url}/{uri_path}"

    response = requests.get(full_uri)

    if not response.ok:
        print(f"Error code {response.status_code}: error fetching from poke-api")
        return None
    contents = response.content
    contents_json = json.loads(contents)
    return contents_json