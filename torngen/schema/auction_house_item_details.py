import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .item_id import ItemId
from .item_market_listing_item_bonus import ItemMarketListingItemBonus
from .item_market_listing_item_stats import ItemMarketListingItemStats
from .item_uid import ItemUid
from .torn_item_type_enum import TornItemTypeEnum
from .torn_item_weapon_type_enum import TornItemWeaponTypeEnum


@dataclass
class AuctionHouseItemDetails(BaseSchema):
    """
    JSON object of `AuctionHouseItemDetails`.
    """

    uid: ItemUid
    type: TornItemTypeEnum
    sub_type: None | TornItemWeaponTypeEnum
    stats: None | ItemMarketListingItemStats
    rarity: None | typing.Literal["yellow", "orange", "red"]
    name: str
    id: ItemId
    bonuses: None | typing.List[ItemMarketListingItemBonus]

    @staticmethod
    def parse(data):
        return AuctionHouseItemDetails(
            uid=BaseSchema.parse(data.get("uid"), ItemUid),
            type=BaseSchema.parse(data.get("type"), TornItemTypeEnum),
            sub_type=BaseSchema.parse(
                data.get("sub_type"), None | TornItemWeaponTypeEnum
            ),
            stats=BaseSchema.parse(
                data.get("stats"), None | ItemMarketListingItemStats
            ),
            rarity=BaseSchema.parse(
                data.get("rarity"), None | typing.Literal["yellow", "orange", "red"]
            ),
            name=BaseSchema.parse(data.get("name"), str),
            id=BaseSchema.parse(data.get("id"), ItemId),
            bonuses=BaseSchema.parse(
                data.get("bonuses"), None | typing.List[ItemMarketListingItemBonus]
            ),
        )
