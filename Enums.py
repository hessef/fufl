# =============================================================================
# This is just a collection of Enums to help improve the readability of
# the code in other modules
# =============================================================================
from enum import IntEnum
class debug_level(IntEnum):
    NONE    = 0,
    INFO    = 1,
    VERBOSE = 2