import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema


@dataclass
class ChristmasTownHat(BaseSchema):
    """
    JSON object of `ChristmasTownHat`.
    """

    name: str
    id: int

    @staticmethod
    def parse(data):
        return ChristmasTownHat(
            name=BaseSchema.parse(data.get("name"), str),
            id=BaseSchema.parse(data.get("id"), int),
        )
