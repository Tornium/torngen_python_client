from ..base_path import Path
from ..base_query import BaseQuery
from ..parameter import Parameter
from ..schema.torn_stock_detailed_response import TornStockDetailedResponse


class TornStockId(BaseQuery):
    """
    A collection of paths representing `TornStockId`.
    """

    stocks = Path(
        "/torn/{stockId}/stocks",
        TornStockDetailedResponse,
        stockId=Parameter("stockId", "path", required=True, deprecated=False),
        cat=Parameter("cat", "query", required=False, deprecated=False),
        timestamp=Parameter("timestamp", "query", required=False, deprecated=False),
        comment=Parameter("comment", "query", required=False, deprecated=False),
        key=Parameter("key", "query", required=False, deprecated=False),
    )
    """
    `/torn/{stockId}/stocks`: Get specific stock with chart history
    Requires public access key. The 'cat' parameter selects the period of 'chart.history', which is the last hour by default.

    # Parameters
    - stockId : Stock id
    - cat : Period of the chart history. Defaults to &#39;hour&#39;.
    - timestamp : Timestamp to bypass cache
    - comment : Comment for your tool/service/bot/website to be visible in the logs.
    - key : API key (Public). It&#39;s not required to use this parameter when passing the API key via the Authorization header.
    
    """

    def __init__(self):
        super().__init__(base_path="torn/{stockId}")
