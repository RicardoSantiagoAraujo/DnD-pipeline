from prefect import flow
import os
from typing import List
from dnd_pipeline.src.schema import Monster
import dnd_pipeline.src.tasks as my_tasks
from typing import Union, List

output_folder = "./output"


@flow(name="DND Monster Pipeline")
def monster_pipeline(
    monster_list: List[str] = [],
    n_monsters: Union[int, None] = None,
    fields_to_keep: dict = {},
    only_monsters_with_images: bool = False,
) -> None:
    """Main pipeline/flow function to request qnd output desired data from DnD API

    Args:
        monster_list (List[str], optional): List of monsters to be requested. If empty, 5 monsters are selected at random. Defaults to [].
    """
    if len(monster_list) == 0:
        if not only_monsters_with_images:
            print(f"Getting {n_monsters} monsters at random ...")
            monsters = my_tasks.get_random_monsters(n_monsters)
        else:
            print(f"Getting  all monsters at with image ...")
            monsters = my_tasks.get_monsters_with_image()
    else:
        print(f"Getting selected list of {len(monster_list)} monsters ...")
        monsters = my_tasks.get_target_monsters(monster_list)

    # Keep only desired fields as per user instructions
    monsters = my_tasks.drop_unnecessary_fields(monsters, fields_to_keep)

    # Validate structure with pydantic
    print("\n🔮🪄  List of monsters:")
    for index, (k, v) in enumerate(monsters.items()):
        print(f"\t🧌  {index+1} - {k}")
        Monster(**v)

    # convert dictionary of dicts into a list of dicts for the sake of being identical to the provided example
    monsters = list(monsters.values())

    # save as json file
    if not only_monsters_with_images:
        my_tasks.save_to_json(monsters, os.path.join(output_folder, "monsters.json"))
    else:
        my_tasks.save_to_json(monsters, os.path.join(output_folder, "monsters_with_imgs.json"))
