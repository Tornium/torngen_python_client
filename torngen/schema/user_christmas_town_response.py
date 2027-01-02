import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .user_christmas_town import UserChristmasTown


@dataclass
class UserChristmasTownResponse(BaseSchema):
    """
    JSON object of `UserChristmasTownResponse`.
    """

    christmastown: UserChristmasTown

    @staticmethod
    def parse(data):
        return UserChristmasTownResponse(
            christmastown=BaseSchema.parse(
                data.get("christmastown"), UserChristmasTown
            ),
        )
