import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .request_metadata_with_links import RequestMetadataWithLinks
from .user_player_list import UserPlayerList


@dataclass
class UserPlayerListsResponse(BaseSchema):
    """
    JSON object of `UserPlayerListsResponse`.
    """

    playerlists: typing.List[UserPlayerList]
    _metadata: RequestMetadataWithLinks

    @staticmethod
    def parse(data):
        return UserPlayerListsResponse(
            playerlists=BaseSchema.parse(
                data.get("playerlists"), typing.List[UserPlayerList]
            ),
            _metadata=BaseSchema.parse(data.get("_metadata"), RequestMetadataWithLinks),
        )
