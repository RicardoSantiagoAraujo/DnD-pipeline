from pydantic import BaseModel, ConfigDict
from typing import List


class Action(BaseModel):
    """Schema for the action data model

    Inherits from:
        BaseModel: Provided by Pydantic for data validation and serialization.
    """

    name: str
    desc: str


class Monster(BaseModel):
    """Schema for the monster data model

    Inherits from:
        BaseModel: Provided by Pydantic for data validation and serialization.
    """

    # model_config = ConfigDict(extra="forbid")  # raise an error on extra fields in dict
    name: str
    hit_points: int
    armor_class: int
    actions: List[Action]
