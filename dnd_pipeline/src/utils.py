import requests
from urllib.parse import urljoin
import random 

base_url = "https://api.open5e.com/monsters/"


def fetch_monster_by_index(monster: str) -> dict:
    response = requests.get(urljoin(base_url, monster))
    response.raise_for_status()
    return response.json()


def fetch_monster_random() -> dict:
    monster_count = requests.get(base_url).json()["count"]
    random_number = random.randint(1, monster_count)
    response = requests.get(urljoin(base_url, f"?limit=1&page={random_number}"))
    response.raise_for_status()
    return response.json()["results"][0]
