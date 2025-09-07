import requests
from urllib.parse import urljoin
import random
import time

base_url = "https://api.open5e.com/monsters/"


def fetch_monster_by_index(monster: str) -> dict:
    """Fetch a monster by its string index

    Args:
        monster (str): the string that indexes the monster on the DnD API

    Returns:
        dict: Dictionary with all fields corresponding to the monster
    """
    url = urljoin(base_url, monster)
    response = requests.get(url)
    response.raise_for_status()

    return response.json()


def fetch_monster_length() -> int:
    """Fetch total number of monsters provided by the API

    Returns:
        int: total number of monsters
    """
    return requests.get(base_url).json()["count"]


def fetch_monster_by_nb(monster_nb: int) -> dict:
    """Fetch a monster based on its position in the API list

    Args:
        monster_nb (int): The position of the monster in the list

    Returns:
        dict: Dictionary with all of the monster's data
    """
    url = urljoin(base_url, f"?limit=1&ordering=slug&page={monster_nb}")
    response = requests.get(url)
    response.raise_for_status()
    return response.json()["results"][0]


used_numbers = set()  # Stores previously used random numbers


def fetch_monster_random(total_monsters_count: int) -> dict:
    """Fetch a monster at random without repetition

    Args:
        total_monsters_count (int): Total number of monsters available, to limit the randomization range

    Returns:
        dict: Dictionary with all of the monster's data
    """
    # time.sleep(0.05)
    global used_numbers
    # Get a unique random number that has NOT been used already
    while True:
        random_number = random.randint(1, total_monsters_count)
        # Check if number has been used and if so, take another one
        if random_number not in used_numbers:
            used_numbers.add(random_number)
            break

    url = urljoin(base_url, f"?limit=1&page={random_number}")
    response = requests.get(url)
    response.raise_for_status()
    return response.json()["results"][0]


def print_elapsed_time(start_time: time) -> None:
    """Print elapsed time since a given time

    Args:
        start_time (time): the stating time from which the elapsed time is to be determined
    """
    end_time = time.time()  # record end
    duration = end_time - start_time
    print(f"Pipeline duration: \033[32m{duration:.2f}\033[0m seconds\n")
