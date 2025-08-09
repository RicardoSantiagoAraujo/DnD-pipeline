from prefect import flow, task
import os
from typing import List
import json
from dnd_pipeline.src.utils import fetch_monster_by_index, fetch_monster_random
from dnd_pipeline.src.schema import Monster

output_folder = "./output"


@task
def get_random_monsters():
    data_monsters = {}
    for i in range(5):
        monster = fetch_monster_random()
        data_monsters[monster["name"]] = monster
    return data_monsters


@task
def get_target_monsters(monster_names: list) -> dict:
    data_monsters = {}
    for name in monster_names:
        data_monsters[name] = fetch_monster_by_index(name.lower().replace(" ", "-"))
    return data_monsters


@task
def drop_unecessary_fields(full_dict: dict, fields_to_keep: dict) -> dict:
    """Drop any object field that is not explicitidly selected

    Args:
        full_dict (dict): dictionary of full monster dictionaries as obtained via API

    Returns:
        dict: Dictionary of simplified dictionaries
    """
    # dictionary in which the simplified monster entries will be placed
    simplified_dict = {}

    # Iterate over dict monsters
    for monster_k, monster_v in full_dict.items():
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
                for list_item in monster_v[field_k]:
                    # copy only desired ones into the simplified dict with a list comprehension
                    simplified_dict[monster_k][field_k].append(
                        {item: list_item[item] for item in list_item if item in field_v}
                    )
    return simplified_dict


@task
def save_to_json(dict_to_save, path=os.path.join(output_folder, "monsters.json")):
    # make sure output folder exists
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # save to output folder
    with open(path, "w") as f:
        json.dump(dict_to_save, f, indent=2)
    print(f"saved {len(dict_to_save)} items to {path}")


@flow(name="DND Monster Pipeline")
def monster_pipeline(monster_list: List[str] = [], fields_to_keep: dict = {}):
    """Main pipeline function to request qnd output desired data from DnD API

    Args:
        monster_list (List[str], optional): List of monsters to be requested. If empty, 5 monsters are selected at random. Defaults to [].
    """
    if len(monster_list) == 0:
        monsters = get_random_monsters()
    else:
        monsters = get_target_monsters(monster_list)

    # Keep only desired fields as per user instructions
    monsters = drop_unecessary_fields(monsters, fields_to_keep)

    # Validate structure with pydantic
    for k, v in monsters.items():
        # print(m)
        # print(monsters[m])
        Monster(**v)

    # convert dictionary of dicts into a list of dicts for the sake of being identical to the provided example
    monsters = list(monsters.values())

    # save as json file
    save_to_json(monsters)
