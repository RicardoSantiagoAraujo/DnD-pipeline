import requests
from urllib.parse import urljoin
import random
import time

base_url = "https://api.open5e.com/monsters/"


def fetch_monster_by_index(monster: str) -> dict:
    response = requests.get(urljoin(base_url, monster))
    response.raise_for_status()
    return response.json()


def fetch_monster_length() -> dict:
    return requests.get(base_url).json()["count"]


def fetch_monster_random(total_monsters_count: int) -> dict:
    random_number = random.randint(1, total_monsters_count)
    response = requests.get(urljoin(base_url, f"?limit=1&page={random_number}"))
    response.raise_for_status()
    return response.json()["results"][0]


def print_elapsed_time(start_time: time) -> None:
    end_time = time.time()  # record end
    duration = end_time - start_time
    print(f"Pipeline duration: \033[32m{duration:.2f}\033[0m seconds\n")
