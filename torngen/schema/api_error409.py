import typing

from .error_endpoint_closed_until_attacking_period import (
    ErrorEndpointClosedUntilAttackingPeriod,
)
from .error_must_migrate_to_crimes_v2 import ErrorMustMigrateToCrimesV2
from .error_must_migrate_to_organized_crimes_v2 import (
    ErrorMustMigrateToOrganizedCrimesV2,
)
from .error_race_not_finished import ErrorRaceNotFinished

ApiError409 = (
    ErrorEndpointClosedUntilAttackingPeriod
    | ErrorMustMigrateToOrganizedCrimesV2
    | ErrorRaceNotFinished
    | ErrorMustMigrateToCrimesV2
)
