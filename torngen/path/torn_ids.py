from ..base_path import Path
from ..base_query import BaseQuery
from ..parameter import Parameter
from ..schema.torn_honors_response import TornHonorsResponse
from ..schema.torn_item_bonuses_response import TornItemBonusesResponse
from ..schema.torn_item_details_response import TornItemDetailsResponse
from ..schema.torn_item_stats_response import TornItemStatsResponse
from ..schema.torn_items_response import TornItemsResponse
from ..schema.torn_medals_response import TornMedalsResponse


class TornIds(BaseQuery):
    """
    A collection of paths representing `TornIds`.
    """

    medals = Path(
        "/torn/{ids}/medals",
        TornMedalsResponse,
        ids=Parameter("ids", "path", required=True, deprecated=False),
        timestamp=Parameter("timestamp", "query", required=False, deprecated=False),
        comment=Parameter("comment", "query", required=False, deprecated=False),
        key=Parameter("key", "query", required=False, deprecated=False),
    )
    """
    `/torn/{ids}/medals`: Get specific medals
    Requires public access key.

    # Parameters
    - ids : Medal id or a list of medal ids (comma separated)
    - timestamp : Timestamp to bypass cache
    - comment : Comment for your tool/service/bot/website to be visible in the logs.
    - key : API key (Public). It&#39;s not required to use this parameter when passing the API key via the Authorization header.
    
    """

    honors = Path(
        "/torn/{ids}/honors",
        TornHonorsResponse,
        ids=Parameter("ids", "path", required=True, deprecated=False),
        timestamp=Parameter("timestamp", "query", required=False, deprecated=False),
        comment=Parameter("comment", "query", required=False, deprecated=False),
        key=Parameter("key", "query", required=False, deprecated=False),
    )
    """
    `/torn/{ids}/honors`: Get specific honors
    Requires public access key.

    # Parameters
    - ids : Honor id or a list of honor ids (comma separated)
    - timestamp : Timestamp to bypass cache
    - comment : Comment for your tool/service/bot/website to be visible in the logs.
    - key : API key (Public). It&#39;s not required to use this parameter when passing the API key via the Authorization header.
    
    """

    itemstats = Path(
        "/torn/{ids}/itemstats",
        TornItemStatsResponse,
        ids=Parameter("ids", "path", required=True, deprecated=False),
        timestamp=Parameter("timestamp", "query", required=False, deprecated=False),
        comment=Parameter("comment", "query", required=False, deprecated=False),
        key=Parameter("key", "query", required=False, deprecated=False),
    )
    """
    `/torn/{ids}/itemstats`: Get specific item(s) stats
    Requires public key.

    # Parameters
    - ids : Item uid or a list of item uids (comma separated), 25 uids maximum
    - timestamp : Timestamp to bypass cache
    - comment : Comment for your tool/service/bot/website to be visible in the logs.
    - key : API key (Public). It&#39;s not required to use this parameter when passing the API key via the Authorization header.
    
    """

    items = Path(
        "/torn/{ids}/items",
        TornItemsResponse,
        ids=Parameter("ids", "path", required=True, deprecated=False),
        sort=Parameter("sort", "query", required=False, deprecated=False),
        timestamp=Parameter("timestamp", "query", required=False, deprecated=False),
        comment=Parameter("comment", "query", required=False, deprecated=False),
        key=Parameter("key", "query", required=False, deprecated=False),
    )
    """
    `/torn/{ids}/items`: Get information about items
    Requires public key. Details are always populated when available.

    # Parameters
    - ids : Item id or a list of item ids (comma separated)
    - sort : Sort rows from newest to oldest Default ordering is ascending
    - timestamp : Timestamp to bypass cache
    - comment : Comment for your tool/service/bot/website to be visible in the logs.
    - key : API key (Public). It&#39;s not required to use this parameter when passing the API key via the Authorization header.
    
    """

    itemdetails = Path(
        "/torn/{ids}/itemdetails",
        TornItemDetailsResponse,
        ids=Parameter("ids", "path", required=True, deprecated=False),
        timestamp=Parameter("timestamp", "query", required=False, deprecated=False),
        comment=Parameter("comment", "query", required=False, deprecated=False),
        key=Parameter("key", "query", required=False, deprecated=False),
    )
    """
    `/torn/{ids}/itemdetails`: Get details for specific item(s)
    Requires public key.

    # Parameters
    - ids : Item uid or a list of item uids (comma separated), 25 uids maximum
    - timestamp : Timestamp to bypass cache
    - comment : Comment for your tool/service/bot/website to be visible in the logs.
    - key : API key (Public). It&#39;s not required to use this parameter when passing the API key via the Authorization header.
    
    """

    itembonuses = Path(
        "/torn/{ids}/itembonuses",
        TornItemBonusesResponse,
        ids=Parameter("ids", "path", required=True, deprecated=False),
        timestamp=Parameter("timestamp", "query", required=False, deprecated=False),
        comment=Parameter("comment", "query", required=False, deprecated=False),
        key=Parameter("key", "query", required=False, deprecated=False),
    )
    """
    `/torn/{ids}/itembonuses`: Get information about specific weapon and armor bonuses
    Requires public key. For weapon bonuses, 'items' lists the weapons a bonus can appear on: the weapons that can be generated with it as a random bonus, and the weapons that always have it. For armor bonuses, 'items' lists the armor pieces that have the bonus.

    # Parameters
    - ids : Bonus id or a list of bonus ids (comma separated)
    - timestamp : Timestamp to bypass cache
    - comment : Comment for your tool/service/bot/website to be visible in the logs.
    - key : API key (Public). It&#39;s not required to use this parameter when passing the API key via the Authorization header.
    
    """

    def __init__(self):
        super().__init__(base_path="torn/{ids}")
