import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .christmas_town_modifier_type_enum import ChristmasTownModifierTypeEnum


@dataclass
class ChristmasTownOrnament(BaseSchema):
    """
    JSON object of `ChristmasTownOrnament`.
    """

    name: str
    modifier_type: ChristmasTownModifierTypeEnum
    modifier: int
    id: int

    @staticmethod
    def parse(data):
        return ChristmasTownOrnament(
            name=BaseSchema.parse(data.get("name"), str),
            modifier_type=BaseSchema.parse(
                data.get("modifier_type"), ChristmasTownModifierTypeEnum
            ),
            modifier=BaseSchema.parse(data.get("modifier"), int),
            id=BaseSchema.parse(data.get("id"), int),
        )
