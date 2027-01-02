from ..base_path import Path
from ..base_query import BaseQuery
from ..parameter import Parameter
from ..schema.forum_categories_response import ForumCategoriesResponse
from ..schema.forum_lookup_response import ForumLookupResponse
from ..schema.forum_search_response import ForumSearchResponse
from ..schema.forum_threads_response import ForumThreadsResponse
from ..schema.timestamp_response import TimestampResponse


class Forum(BaseQuery):
    """
    A collection of paths representing `Forum`.
    """

    search = Path(
        "/forum/search",
        ForumSearchResponse,
        name=Parameter("name", "query", required=False, deprecated=False),
        target=Parameter("target", "query", required=False, deprecated=False),
        filters=Parameter("filters", "query", required=False, deprecated=False),
        cat=Parameter("cat", "query", required=False, deprecated=False),
        striptags=Parameter("striptags", "query", required=False, deprecated=False),
        cursor=Parameter("cursor", "query", required=False, deprecated=False),
        timestamp=Parameter("timestamp", "query", required=False, deprecated=False),
        comment=Parameter("comment", "query", required=False, deprecated=False),
        key=Parameter("key", "query", required=False, deprecated=False),
    )
    """
    `/forum/search`: Search forum posts
    Requires public access key. Searches the publicly available forum categories the same way the forum search does and returns 20 posts per page, newest first. Use the 'prev' and 'next' links in '_metadata' to move between pages; 'total' is counted on the first page and carried over by these links. This selection is standalone and cannot be used together with other selections. Limited to 20 searches per minute per player; error 5 is returned once the limit is reached. The 'name' parameter is the search text. It supports the forum search syntax: '+word' (required), '-word' (excluded) and quoted phrases. The 'target' parameter limits the search to posts of one player ID. The 'cat' parameter limits the search to one forum category ID. Examples: * `name=test` - posts containing 'test'. * `name=test&target=1` - posts by player 1 containing 'test'. * `name=test&target=1&filters=titles` - threads by player 1 with 'test' in the title. * `name=+test -bug` - posts containing 'test' but not 'bug'. * `name="test server"` - posts containing the exact phrase 'test server'.

    # Parameters
    - name : Name to search for.
    - target : N/A
    - filters : Which posts to search. Default is &#39;all&#39;.
    - cat : N/A
    - striptags : Determines if fields include HTML or not (&#39;Hospitalized by &lt;a href=...&gt;user&lt;/a&gt;&#39; vs &#39;Hospitalized by user&#39;).
    - cursor : Opaque cursor from the pagination links.
    - timestamp : Timestamp to bypass cache
    - comment : Comment for your tool/service/bot/website to be visible in the logs.
    - key : API key (Public). It&#39;s not required to use this parameter when passing the API key via the Authorization header.
    
    """

    lookup = Path(
        "/forum/lookup",
        ForumLookupResponse,
        timestamp=Parameter("timestamp", "query", required=False, deprecated=False),
        comment=Parameter("comment", "query", required=False, deprecated=False),
        key=Parameter("key", "query", required=False, deprecated=False),
    )
    """
    `/forum/lookup`: Get all available forum selections
    Requires public access key.

    # Parameters
    - timestamp : Timestamp to bypass cache
    - comment : Comment for your tool/service/bot/website to be visible in the logs.
    - key : API key (Public). It&#39;s not required to use this parameter when passing the API key via the Authorization header.
    
    """

    threads = Path(
        "/forum/threads",
        ForumThreadsResponse,
        limit=Parameter("limit", "query", required=False, deprecated=False),
        sort=Parameter("sort", "query", required=False, deprecated=False),
        from_=Parameter("from", "query", required=False, deprecated=False),
        to=Parameter("to", "query", required=False, deprecated=False),
        timestamp=Parameter("timestamp", "query", required=False, deprecated=False),
        comment=Parameter("comment", "query", required=False, deprecated=False),
        key=Parameter("key", "query", required=False, deprecated=False),
    )
    """
    `/forum/threads`: Get threads across all forum categories
    Requires public access key.

    # Parameters
    - limit : N/A
    - sort : Sorted by the greatest timestamps
    - from_ : Timestamp that sets the lower limit for the data returned. Data returned will be after this time
    - to : Timestamp that sets the upper limit for the data returned. Data returned will be up to and including this time
    - timestamp : Timestamp to bypass cache
    - comment : Comment for your tool/service/bot/website to be visible in the logs.
    - key : API key (Public). It&#39;s not required to use this parameter when passing the API key via the Authorization header.
    
    """

    timestamp = Path(
        "/forum/timestamp",
        TimestampResponse,
        timestamp=Parameter("timestamp", "query", required=False, deprecated=False),
        comment=Parameter("comment", "query", required=False, deprecated=False),
        key=Parameter("key", "query", required=False, deprecated=False),
    )
    """
    `/forum/timestamp`: Get current server time
    Requires public access key.

    # Parameters
    - timestamp : Timestamp to bypass cache
    - comment : Comment for your tool/service/bot/website to be visible in the logs.
    - key : API key (Public). It&#39;s not required to use this parameter when passing the API key via the Authorization header.
    
    """

    categories = Path(
        "/forum/categories",
        ForumCategoriesResponse,
        timestamp=Parameter("timestamp", "query", required=False, deprecated=False),
        comment=Parameter("comment", "query", required=False, deprecated=False),
        key=Parameter("key", "query", required=False, deprecated=False),
    )
    """
    `/forum/categories`: Get publicly available forum categories
    Requires public access key.

    # Parameters
    - timestamp : Timestamp to bypass cache
    - comment : Comment for your tool/service/bot/website to be visible in the logs.
    - key : API key (Public). It&#39;s not required to use this parameter when passing the API key via the Authorization header.
    
    """

    def __init__(self):
        super().__init__(base_path="forum")
