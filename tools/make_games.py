import json

def generate_games():
    games = [
        {
            "title": "Grand Theft Auto V",
            "region": "EU",
            "title_id": "CUSA00411",
            "version": "01.57",
            "update_url": "https://www.orbispatches.com/CUSA00411",
            "mods_url": "",
            "menu_mod_url": ""
        }
    ]

    with open("games.json", "w", encoding="utf-8") as f:
        json.dump(games, f, indent=4)
    print("games.json created successfully.")

if __name__ == "__main__":
    generate_games()