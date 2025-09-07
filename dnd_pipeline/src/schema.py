from pydantic import BaseModel, ConfigDict
from typing import List, Union , get_origin, get_args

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
    slug: str
    hit_points: int
    armor_class: int
    desc: str
    size : str
    type: str
    challenge_rating: str
    img_main: Union[str, None]
    actions: List[Action]

    @classmethod
    def get_attribute_dict(cls):
        dict = {}
        for attr, type_ in cls.__annotations__.items():
            origin = get_origin(type_)
            if origin is list or origin is List:
                # Get the type inside the List[...] (e.g., Action)
                inner_type = get_args(type_)[0]
                if hasattr(inner_type, '__annotations__'):
                    # Get fields of the inner type
                    inner_fields = list(inner_type.__annotations__.keys())
                    dict[attr] = inner_fields
                else:
                    dict[attr] = ['<unknown inner type>']
            else:
                dict[attr] = None
        return dict