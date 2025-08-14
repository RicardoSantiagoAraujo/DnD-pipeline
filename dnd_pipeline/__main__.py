from dnd_pipeline.src.pipeline import monster_pipeline
from dnd_pipeline.src.utils import print_elapsed_time
import time
import json
import argparse
import requests_cache
from dnd_pipeline.src.schema import Monster
# Cache responses for 1 hour (3600 seconds)
requests_cache.install_cache("my_cache", expire_after=3600)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="\033[32m"
        + "⚔️🐲🎲🔥 Dungeons and Dragon : The Pipeline  🔥🎲🐲⚔️"
        + "\033[0m",
        prog="\033[34m" + f"python -m dnd_pipeline" + "\033[0m",
    )

    parser.add_argument(
        "-m",
        "--monsters",
        nargs="+",
        type=str,
        help="Space-separated list of monsters to be fetched, each wrapped in quotes (e.g. Monster Name) or written as a dashed code (e.g. monster-name)",
        default=[],
    )
    parser.add_argument(
        "-r",
        "--random",
        type=int,
        help=" Provide number of monsters if you want a random selection to be fetched",
        default=None,
    )
    args = parser.parse_args()

    # 1 ==== Handle user CLI arguments

    # HANDLE EMPTY CLI ARGUMENTS
    if args.monsters == [] and args.random is None:
        print(
            "\033[31m"
            + "\n⚠️\tPlease provide --monsters OR --random argument. Exiting pipeline..."
            + "\033[0m"
        )
        exit(1)
    # HANDLE INCOMPATIBLE CLI ARGUMENTS
    elif len(args.monsters) > 0 and args.random is not None:
        print(
            "\033[31m"
            + "\n⚠️\tOnly one of --monsters OR --random is allowed at a time. Exiting pipeline..."
            + "\033[0m"
        )
        exit(1)
        target_monsters = args.monsters

    # HANDLE CORRECT CLI ARGUMENTS
    target_monsters = []
    n_monsters = None
    if len(args.monsters) > 0:
        target_monsters = args.monsters
    elif args.random is not None:
        n_monsters = args.random

    # 2 ==== Specify which fields and subfields you want.
    # For the time being, any updates here must also be performed in monster schema
    fields_to_keep_old = {
        "name": None,
        "desc" : None,
        "size" : None,
        "type" : None,
        "challenge_rating": None,
        "hit_points": None,
        "armor_class": None,
        "img_main" : None,
        "actions": ["name", "desc"],
    } 
    # ALTERNATIVELY, you can use the Monster schema to get the fields dynamically
    print(fields_to_keep_old)
    fields_to_keep = Monster.get_attribute_dict() 
    print(fields_to_keep)
    print(fields_to_keep_old == fields_to_keep)

    # 3 ==== Run prefect pipeline
    start_time = time.time()  # record start
    monster_pipeline(target_monsters, n_monsters, fields_to_keep)

    # Print duration
    print_elapsed_time(start_time)
