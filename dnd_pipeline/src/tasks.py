from prefect import task
import os
import json
import random
import time
from typing import Union, List
from dnd_pipeline.src.utils import (
    fetch_monster_by_index,
    fetch_monster_by_nb,
    fetch_monster_length,
    fetch_monster_random,
)


@task
def get_random_monsters(n_monsters: int) -> dict:
    """task to get a requested number of monsters at random

    Args:
        n_monsters (int): the number of monsters to be obtained

    Returns:
        dict: dictionary of monsters with respective data
    """
    dict_monsters = {}
    total_monsters = fetch_monster_length()
    if n_monsters > total_monsters:
        print(
            f"There are not enough monsters in the DB ! Maximum number avalable: {total_monsters}"
        )
        quit()
    available_numbers = list(range(1, total_monsters + 1))
    random.shuffle(available_numbers)
    for i in range(n_monsters):
        ### Option ONE: use number from randomized list, avoiding repetition
        random_number = available_numbers.pop()
        monster = fetch_monster_by_nb(random_number)
        ### Option TWO: randomize number in function
        # monster = fetch_monster_random(total_monsters)
        # using slug instead of name since slug is always unique, unlike name
        dict_monsters[monster["slug"]] = monster
    return dict_monsters



@task
def get_monsters_with_image() -> dict:
    """task to get a requested number of monsters, all having an image

    Returns:
        dict: dictionary of monsters with respective data
    """
    dict_monsters = {}
    total_monsters = fetch_monster_length()
    available_numbers = list(range(1, total_monsters + 1))
    i = 2000
    n_monsters_with_image = 0
    list_names_monsters_with_image = []
    while i < total_monsters:
        time.sleep(0.1)
        i += 1
        print(f"({i}/{total_monsters})looking for monster with image, found so far {n_monsters_with_image} ...")
        print(f"Monster names with image so far: {list_names_monsters_with_image}")
        monster = fetch_monster_by_nb(i)
        if monster["img_main"] is not None and monster["img_main"] != "http://api.open5e.com/":
            print(f"found monster {monster['name']} with image !")
            list_names_monsters_with_image.append(monster["name"])
            dict_monsters[monster["slug"]] = monster
            n_monsters_with_image += 1
        if len(available_numbers) == 0:
            print("ran out of monsters to try !")
            break
    return dict_monsters


@task
def get_target_monsters(monster_names: list) -> dict:
    """task to get monsters from a passed list of names

    Args:
        monster_names (list): list with names of monsters to be recovered. Repeats will be ignored.

    Returns:
        dict: dictionary of monsters with respective data
    """
    dict_monsters = {}
    for name in monster_names:
        dict_monsters[name] = fetch_monster_by_index(name.lower().replace(" ", "-"))
    return dict_monsters


@task
def drop_unnecessary_fields(full_dict: dict, fields_to_keep: dict) -> dict:
    """Task to drop any object field that is not explicitidly selected

    Args:
        full_dict (dict): dictionary of full monster dictionaries as obtained via API

    Returns:
        dict: Dictionary of simplified dictionaries for each monster
    """
    # dictionary in which the simplified monster entries will be placed
    simplified_dict = {}

    # Iterate over dict monsters
    for index, (monster_k, monster_v) in enumerate(full_dict.items()):
        # create an empty dictionary for each monster
        simplified_dict[monster_k] = {}

        # iterate over fields that will be copied into the simplified dict
        for field_k, field_v in fields_to_keep.items():
            # if the value is empty, copy the field into the simplified dict as is
            if field_v == None:
                simplified_dict[monster_k][field_k] = monster_v[field_k]
            # otherwise, assume value is a list of subfields
            else:
                # place an empty list in the simplified dictionary
                simplified_dict[monster_k][field_k] = []
                # iterate over subfields
                if monster_v[field_k] == None:
                    # if list is empty, don't try to do anything
                    continue
                for list_item in monster_v[field_k]:
                    # copy only desired ones into the simplified dict with a list comprehension
                    simplified_dict[monster_k][field_k].append(
                        {item: list_item[item] for item in list_item if item in field_v}
                    )
    return simplified_dict


@task
def save_to_json(dict_to_save: Union[dict, List[dict]], dest_path: str) -> None:
    """Task to save a dictionary or a list of dictionaries to a desired directory as a json file.

    Args:
        dict_to_save (dict): Dictionary/List of dictionaries to be saved as a json file
        dest_path (str): Path where the json file will be written
    """
    # make sure output folder exists
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    # save to output folder
    with open(dest_path, "w") as f:
        json.dump(dict_to_save, f, indent=2)
    print(
        "\033[32m"
        + f"\n✅ saved {len(dict_to_save)} items to {dest_path} \n"
        + "\033[0m"
    )  ### print in green
