import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .key_log_parameter_name_enum import KeyLogParameterNameEnum


@dataclass
class KeyLogResponse(BaseSchema):
    """
    JSON object of `KeyLogResponse`.
    """

    log: typing.List[
        typing.TypedDict(
            "",
            {
                "type": str,
                "timestamp": int,
                "selections": str,
                "parameters": typing.List[
                    typing.TypedDict(
                        "", {"value": str, "name": KeyLogParameterNameEnum}
                    )
                ],
                "is_cached": bool,
                "ip": str,
                "id": None | str | int,
                "comment": typing.Optional[None | str],
            },
        )
    ]

    @staticmethod
    def parse(data):
        return KeyLogResponse(
            log=BaseSchema.parse(
                data.get("log"),
                typing.List[
                    typing.TypedDict(
                        "",
                        {
                            "type": str,
                            "timestamp": int,
                            "selections": str,
                            "parameters": typing.List[
                                typing.TypedDict(
                                    "", {"value": str, "name": KeyLogParameterNameEnum}
                                )
                            ],
                            "is_cached": bool,
                            "ip": str,
                            "id": None | str | int,
                            "comment": typing.Optional[None | str],
                        },
                    )
                ],
            ),
        )
