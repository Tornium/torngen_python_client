import typing

from .error_api_disabled import ErrorApiDisabled
from .error_closed_temporarily import ErrorClosedTemporarily

ApiError503 = ErrorClosedTemporarily | ErrorApiDisabled
