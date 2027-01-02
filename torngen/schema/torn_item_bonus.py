import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .item_bonus_id import ItemBonusId
from .item_id import ItemId
from .torn_item_bonus_type_enum import TornItemBonusTypeEnum


@dataclass
class TornItemBonus(BaseSchema):
    """
    JSON object of `TornItemBonus`.
    """

    type: TornItemBonusTypeEnum
    name: str
    items: typing.List[ItemId]
    id: ItemBonusId
    description: str

    @staticmethod
    def parse(data):
        return TornItemBonus(
            type=BaseSchema.parse(data.get("type"), TornItemBonusTypeEnum),
            name=BaseSchema.parse(data.get("name"), str),
            items=BaseSchema.parse(data.get("items"), typing.List[ItemId]),
            id=BaseSchema.parse(data.get("id"), ItemBonusId),
            description=BaseSchema.parse(data.get("description"), str),
        )
