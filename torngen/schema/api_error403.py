import typing

from .error_access_level_too_low import ErrorAccessLevelTooLow
from .error_api_key_paused import ErrorApiKeyPaused
from .error_incorrect_id_entity_relation import ErrorIncorrectIdEntityRelation
from .error_ip_blocked import ErrorIpBlocked
from .error_key_owner_in_federal_jail import ErrorKeyOwnerInFederalJail
from .error_key_temporary_disabled import ErrorKeyTemporaryDisabled
from .error_log_unavailable import ErrorLogUnavailable

ApiError403 = (
    ErrorApiKeyPaused
    | ErrorAccessLevelTooLow
    | ErrorLogUnavailable
    | ErrorKeyTemporaryDisabled
    | ErrorKeyOwnerInFederalJail
    | ErrorIpBlocked
    | ErrorIncorrectIdEntityRelation
)
