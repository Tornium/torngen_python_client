import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .request_metadata_with_links_and_total import RequestMetadataWithLinksAndTotal
from .user_referral import UserReferral


@dataclass
class UserReferralsResponse(BaseSchema):
    """
    JSON object of `UserReferralsResponse`.
    """

    referrals: typing.List[UserReferral]
    _metadata: RequestMetadataWithLinksAndTotal

    @staticmethod
    def parse(data):
        return UserReferralsResponse(
            referrals=BaseSchema.parse(
                data.get("referrals"), typing.List[UserReferral]
            ),
            _metadata=BaseSchema.parse(
                data.get("_metadata"), RequestMetadataWithLinksAndTotal
            ),
        )
