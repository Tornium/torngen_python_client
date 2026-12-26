import typing

from .error_category_selection_unavailable_for_interaction_logs import (
    ErrorCategorySelectionUnavailableForInteractionLogs,
)
from .error_incorrect_category import ErrorIncorrectCategory
from .error_incorrect_log_id import ErrorIncorrectLogId
from .error_invalid_stat_requested import ErrorInvalidStatRequested
from .error_only_available_in_api_v1 import ErrorOnlyAvailableInApiV1
from .error_only_available_in_api_v2 import ErrorOnlyAvailableInApiV2
from .error_only_category_or_stats_allowed import ErrorOnlyCategoryOrStatsAllowed
from .error_wrong_fields import ErrorWrongFields

ApiError400 = (
    ErrorCategorySelectionUnavailableForInteractionLogs
    | ErrorIncorrectLogId
    | ErrorOnlyCategoryOrStatsAllowed
    | ErrorInvalidStatRequested
    | ErrorOnlyAvailableInApiV2
    | ErrorOnlyAvailableInApiV1
    | ErrorIncorrectCategory
    | ErrorWrongFields
)
