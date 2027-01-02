import typing

from .error_incorrect_key import ErrorIncorrectKey
from .error_key_empty import ErrorKeyEmpty

ApiError401 = ErrorIncorrectKey | ErrorKeyEmpty
