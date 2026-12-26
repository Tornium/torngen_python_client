import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .user_blood_type_bag import UserBloodTypeBag


@dataclass
class UserBloodType(BaseSchema):
    """
    JSON object of `UserBloodType`.
    """

    type: typing.Literal["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
    compatible_bags: typing.List[UserBloodTypeBag]
    bag: UserBloodTypeBag

    @staticmethod
    def parse(data):
        return UserBloodType(
            type=BaseSchema.parse(
                data.get("type"),
                typing.Literal["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"],
            ),
            compatible_bags=BaseSchema.parse(
                data.get("compatible_bags"), typing.List[UserBloodTypeBag]
            ),
            bag=BaseSchema.parse(data.get("bag"), UserBloodTypeBag),
        )
