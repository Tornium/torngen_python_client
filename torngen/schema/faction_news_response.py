import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .news import News
from .request_metadata_with_links_and_nanostamp import (
    RequestMetadataWithLinksAndNanostamp,
)


@dataclass
class FactionNewsResponse(BaseSchema):
    """
    JSON object of `FactionNewsResponse`.
    """

    news: typing.List[News]
    _metadata: RequestMetadataWithLinksAndNanostamp

    @staticmethod
    def parse(data):
        return FactionNewsResponse(
            news=BaseSchema.parse(data.get("news"), typing.List[News]),
            _metadata=BaseSchema.parse(
                data.get("_metadata"), RequestMetadataWithLinksAndNanostamp
            ),
        )
