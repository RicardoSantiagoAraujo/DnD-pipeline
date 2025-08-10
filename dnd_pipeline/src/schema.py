from pydantic import BaseModel, ConfigDict
from typing import List


class Action(BaseModel):
    name: str
    desc: str


class Monster(BaseModel):
    # model_config = ConfigDict(extra="forbid")  # raise an error on extra fields in dict
    name: str
    hit_points: int
    armor_class: int
    actions: List[Action]
