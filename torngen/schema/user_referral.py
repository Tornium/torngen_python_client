import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .user_id import UserId
from .user_last_action import UserLastAction
from .user_status import UserStatus


@dataclass
class UserReferral(BaseSchema):
    """
    JSON object of `UserReferral`.
    """

    status: UserStatus
    signed_up: int
    name: str
    level: int
    last_action: UserLastAction
    id: UserId

    @staticmethod
    def parse(data):
        return UserReferral(
            status=BaseSchema.parse(data.get("status"), UserStatus),
            signed_up=BaseSchema.parse(data.get("signed_up"), int),
            name=BaseSchema.parse(data.get("name"), str),
            level=BaseSchema.parse(data.get("level"), int),
            last_action=BaseSchema.parse(data.get("last_action"), UserLastAction),
            id=BaseSchema.parse(data.get("id"), UserId),
        )
