import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .user_gender_enum import UserGenderEnum
from .user_id import UserId
from .user_role_enum import UserRoleEnum
from .user_status import UserStatus


@dataclass
class UserBasic(BaseSchema):
    """
    JSON object of `UserBasic`.
    """

    status: UserStatus
    role: UserRoleEnum
    name: str
    level: int
    is_banned: bool
    id: UserId
    gender: UserGenderEnum

    @staticmethod
    def parse(data):
        return UserBasic(
            status=BaseSchema.parse(data.get("status"), UserStatus),
            role=BaseSchema.parse(data.get("role"), UserRoleEnum),
            name=BaseSchema.parse(data.get("name"), str),
            level=BaseSchema.parse(data.get("level"), int),
            is_banned=BaseSchema.parse(data.get("is_banned"), bool),
            id=BaseSchema.parse(data.get("id"), UserId),
            gender=BaseSchema.parse(data.get("gender"), UserGenderEnum),
        )
