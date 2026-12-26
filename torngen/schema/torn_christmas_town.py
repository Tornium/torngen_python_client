import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .christmas_town_hat import ChristmasTownHat
from .christmas_town_ornament import ChristmasTownOrnament


@dataclass
class TornChristmasTown(BaseSchema):
    """
    JSON object of `TornChristmasTown`.
    """

    snow_globes: typing.List[ChristmasTownOrnament]
    ornaments: typing.List[ChristmasTownOrnament]
    hats: typing.List[ChristmasTownHat]

    @staticmethod
    def parse(data):
        return TornChristmasTown(
            snow_globes=BaseSchema.parse(
                data.get("snow_globes"), typing.List[ChristmasTownOrnament]
            ),
            ornaments=BaseSchema.parse(
                data.get("ornaments"), typing.List[ChristmasTownOrnament]
            ),
            hats=BaseSchema.parse(data.get("hats"), typing.List[ChristmasTownHat]),
        )
