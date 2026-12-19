import typing

from .personal_stats_category_enum import PersonalStatsCategoryEnum
from .racing_race_type_enum import RacingRaceTypeEnum
from .report_type_enum import ReportTypeEnum
from .user_list_enum import UserListEnum
from .user_player_lists_category_enum import UserPlayerListsCategoryEnum

SelectionCategoryEnum = (
    RacingRaceTypeEnum
    | PersonalStatsCategoryEnum
    | UserPlayerListsCategoryEnum
    | UserListEnum
    | ReportTypeEnum
)
