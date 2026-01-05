import requests

def get_pokemon_data(pokemon_id):
    """Fetch Pokémon data from the PokeAPI and return a clean dictionary."""
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        return {
            "id": data["id"],
            "name": data["name"].title(),
            "stats": {
                "hp": data["stats"][0]["base_stat"],
                "attack": data["stats"][1]["base_stat"]
            },
            "type": data["types"][0]["type"]["name"],
            "sprite": data["sprites"]["front_default"]
        }

    except Exception:
        return None