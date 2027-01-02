import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .torn_christmas_town import TornChristmasTown


@dataclass
class TornChristmasTownResponse(BaseSchema):
    """
    JSON object of `TornChristmasTownResponse`.
    """

    christmastown: TornChristmasTown

    @staticmethod
    def parse(data):
        return TornChristmasTownResponse(
            christmastown=BaseSchema.parse(
                data.get("christmastown"), TornChristmasTown
            ),
        )
