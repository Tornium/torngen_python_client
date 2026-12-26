import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .christmas_town_hat import ChristmasTownHat
from .christmas_town_ornament import ChristmasTownOrnament


@dataclass
class UserChristmasTown(BaseSchema):
    """
    JSON object of `UserChristmasTown`.
    """

    today: typing.TypedDict(
        "",
        {
            "wheel_spun": bool,
            "santa_visited": bool,
            "present_picked": bool,
            "coupons_earned": int,
        },
    )
    snow_globes: typing.List[ChristmasTownOrnament]
    ornaments: typing.List[ChristmasTownOrnament]
    modifiers: typing.TypedDict("", {"speed": int, "item_spawn": int})
    keys: typing.TypedDict("", {"silver": int, "golden": int, "bronze": int})
    hats: typing.List[ChristmasTownHat]
    coupons: int
    bucks: int

    @staticmethod
    def parse(data):
        return UserChristmasTown(
            today=BaseSchema.parse(
                data.get("today"),
                typing.TypedDict(
                    "",
                    {
                        "wheel_spun": bool,
                        "santa_visited": bool,
                        "present_picked": bool,
                        "coupons_earned": int,
                    },
                ),
            ),
            snow_globes=BaseSchema.parse(
                data.get("snow_globes"), typing.List[ChristmasTownOrnament]
            ),
            ornaments=BaseSchema.parse(
                data.get("ornaments"), typing.List[ChristmasTownOrnament]
            ),
            modifiers=BaseSchema.parse(
                data.get("modifiers"),
                typing.TypedDict("", {"speed": int, "item_spawn": int}),
            ),
            keys=BaseSchema.parse(
                data.get("keys"),
                typing.TypedDict("", {"silver": int, "golden": int, "bronze": int}),
            ),
            hats=BaseSchema.parse(data.get("hats"), typing.List[ChristmasTownHat]),
            coupons=BaseSchema.parse(data.get("coupons"), int),
            bucks=BaseSchema.parse(data.get("bucks"), int),
        )
