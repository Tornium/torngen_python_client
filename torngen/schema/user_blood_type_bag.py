import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .item_id import ItemId


@dataclass
class UserBloodTypeBag(BaseSchema):
    """
    JSON object of `UserBloodTypeBag`.
    """

    name: str
    id: ItemId

    @staticmethod
    def parse(data):
        return UserBloodTypeBag(
            name=BaseSchema.parse(data.get("name"), str),
            id=BaseSchema.parse(data.get("id"), ItemId),
        )
