import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .item_id import ItemId
from .item_uid import ItemUid


@dataclass
class FactionCrimeRewardItem(BaseSchema):
    """
    JSON object of `FactionCrimeRewardItem`.
    """

    uids: typing.List[ItemUid]
    quantity: int
    id: ItemId

    @staticmethod
    def parse(data):
        return FactionCrimeRewardItem(
            uids=BaseSchema.parse(data.get("uids"), typing.List[ItemUid]),
            quantity=BaseSchema.parse(data.get("quantity"), int),
            id=BaseSchema.parse(data.get("id"), ItemId),
        )
