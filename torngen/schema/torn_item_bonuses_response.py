import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .torn_item_bonus import TornItemBonus


@dataclass
class TornItemBonusesResponse(BaseSchema):
    """
    JSON object of `TornItemBonusesResponse`.
    """

    itembonuses: typing.List[TornItemBonus]

    @staticmethod
    def parse(data):
        return TornItemBonusesResponse(
            itembonuses=BaseSchema.parse(
                data.get("itembonuses"), typing.List[TornItemBonus]
            ),
        )
