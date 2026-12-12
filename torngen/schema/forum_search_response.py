import typing
from dataclasses import dataclass

from ..base_schema import BaseSchema
from .forum_search_post import ForumSearchPost
from .request_metadata_with_links_and_total import RequestMetadataWithLinksAndTotal


@dataclass
class ForumSearchResponse(BaseSchema):
    """
    JSON object of `ForumSearchResponse`.
    """

    search: typing.List[ForumSearchPost]
    _metadata: RequestMetadataWithLinksAndTotal

    @staticmethod
    def parse(data):
        return ForumSearchResponse(
            search=BaseSchema.parse(data.get("search"), typing.List[ForumSearchPost]),
            _metadata=BaseSchema.parse(
                data.get("_metadata"), RequestMetadataWithLinksAndTotal
            ),
        )
