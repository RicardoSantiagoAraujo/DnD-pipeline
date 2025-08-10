from dnd_pipeline.src.pipeline import monster_pipeline
from dnd_pipeline.src.utils import print_elapsed_time
import time

if __name__ == "__main__":
    # 1 ==== Specify which monsters you want (list taken from README)
    target_monsters = ["Goblin", "Skeleton", "Barbed Devil", "Dretch", "Warhorse"]
    # Leave empty to get a random list instead
    target_monsters = []

    # 2 ==== Specify which fields and subfields you want.
    # For the time being, any updates here must also be performed in monster schema
    fields_to_keep = {
        "name": None,
        "hit_points": None,
        "armor_class": None,
        "actions": ["name", "desc"],
    }
    # Run prefect pipeline
    start_time = time.time()  # record start
    monster_pipeline(target_monsters, fields_to_keep)

    # Print duration
    print_elapsed_time(start_time)
