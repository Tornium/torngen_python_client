import typing

from .error_backend_error import ErrorBackendError
from .error_key_read_error import ErrorKeyReadError
from .error_unknown import ErrorUnknown

ApiError500 = ErrorBackendError | ErrorKeyReadError | ErrorUnknown
