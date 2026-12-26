import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .user_blood_type import UserBloodType


@dataclass
class UserBloodTypeResponse(BaseSchema):
    """
    JSON object of `UserBloodTypeResponse`.
    """

    bloodtype: None | UserBloodType

    @staticmethod
    def parse(data):
        return UserBloodTypeResponse(
            bloodtype=BaseSchema.parse(data.get("bloodtype"), None | UserBloodType),
        )
