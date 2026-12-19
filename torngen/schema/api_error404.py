import typing

from .error_city_stats_cron_failed import ErrorCityStatsCronFailed
from .error_file_does_not_exist import ErrorFileDoesNotExist
from .error_incorrect_id import ErrorIncorrectId
from .error_no_competition_available import ErrorNoCompetitionAvailable
from .error_wrong_type import ErrorWrongType

ApiError404 = (
    ErrorNoCompetitionAvailable
    | ErrorCityStatsCronFailed
    | ErrorFileDoesNotExist
    | ErrorIncorrectId
    | ErrorWrongType
)
