# from prefect import task
from prefect.testing.utilities import prefect_test_harness
import dnd_pipeline.src.tasks as my_tasks
import pytest


def test__fetch_monster_by_index():
    with prefect_test_harness():
        expected_value = {
            "slug": "goblin",
            "desc": "",
            "name": "Goblin",
            "size": "Small",
            "type": "Humanoid",
            "subtype": "goblinoid",
            "group": None,
            "alignment": "neutral evil",
            "armor_class": 15,
            "armor_desc": "leather armor, shield",
            "hit_points": 7,
            "hit_dice": "2d6",
            "speed": {"walk": 30},
            "strength": 8,
            "dexterity": 14,
            "constitution": 10,
            "intelligence": 10,
            "wisdom": 8,
            "charisma": 8,
            "strength_save": None,
            "dexterity_save": None,
            "constitution_save": None,
            "intelligence_save": None,
            "wisdom_save": None,
            "charisma_save": None,
            "perception": None,
            "skills": {"stealth": 6},
            "damage_vulnerabilities": "",
            "damage_resistances": "",
            "damage_immunities": "",
            "condition_immunities": "",
            "senses": "darkvision 60 ft., passive Perception 9",
            "languages": "Common, Goblin",
            "challenge_rating": "1/4",
            "cr": 0.25,
            "actions": [
                {
                    "name": "Scimitar",
                    "desc": "Melee Weapon Attack: +4 to hit, reach 5 ft., one target. Hit: 5 (1d6 + 2) slashing damage.",
                    "attack_bonus": 4,
                    "damage_dice": "1d6",
                    "damage_bonus": 2,
                },
                {
                    "name": "Shortbow",
                    "desc": "Ranged Weapon Attack: +4 to hit, range 80/320 ft., one target. Hit: 5 (1d6 + 2) piercing damage.",
                    "attack_bonus": 4,
                    "damage_dice": "1d6",
                    "damage_bonus": 2,
                },
            ],
            "bonus_actions": None,
            "reactions": None,
            "legendary_desc": "",
            "legendary_actions": None,
            "special_abilities": [
                {
                    "name": "Nimble Escape",
                    "desc": "The goblin can take the Disengage or Hide action as a bonus action on each of its turns.",
                }
            ],
            "spell_list": [],
            "page_no": 315,
            "environments": [
                "Hill",
                "Desert",
                "Underdark",
                "Mountains",
                "Grassland",
                "Tundra",
                "Ruin",
                "Feywild",
                "Swamp",
                "Settlement",
                "Sewer",
                "Forest",
                "Jungle",
                "Hills",
                "Caverns",
            ],
            "img_main": None,
            "document__slug": "wotc-srd",
            "document__title": "5e Core Rules",
            "document__license_url": "http://open5e.com/legal",
            "document__url": "http://dnd.wizards.com/articles/features/systems-reference-document-srd",
            "v2_converted_path": "/v2/creatures/srd_goblin/",
        }
        assert my_tasks.fetch_monster_by_index("goblin") == expected_value


@pytest.mark.skip
def test__fetch_monster_by_nb():
    with prefect_test_harness():
        #  TO DO: compare schema
        assert True == True


@pytest.mark.skip
def test__fetch_monster_random():
    with prefect_test_harness():
        #  TO DO: compare schema
        assert True == True


def test__drop_unnecessary_fields():
    with prefect_test_harness():
        expected_value = {
            "object1": {
                "key1": "val1",
                "key2": "val2",
                "key3": None,
                "key4": [
                    {
                        "subkey1": "subval1",
                        "subkey2": "subval2",
                    },
                    {
                        "subkey1": "subval1",
                        "subkey2": None,
                    },
                ],
            }
        }
        fields_to_keep = {
            "key1": None,
            "key3": None,
            "key4": ["subkey1", "subkey2"],
        }
        assert my_tasks.drop_unnecessary_fields(expected_value, fields_to_keep) == {
            "object1": {
                "key1": "val1",
                "key3": None,
                "key4": [
                    {
                        "subkey1": "subval1",
                        "subkey2": "subval2",
                    },
                    {
                        "subkey1": "subval1",
                        "subkey2": None,
                    },
                ],
            }
        }
