from enum import Enum

ALL = "ALL"


class Engine(Enum):
    FDI = "fdi"
    KAMANJA = "kamanja"
    DIRECT = "direct"
    OTHER = "OTHER"
    BLAZE = "blaze"


class FeedType(Enum):
    LIVE = "live"
    DUMP = "daily"
    EXTRACTION = "extraction"
    OTHER = "OTHER"


class DBLayer(Enum):
    REJECTION = "fsys_filename"
    HIVE = "file_name"
    OPS = "name"
    # STATS = "fsys_msgtype"


class RangeCenter(Enum):
    END = -1
    START = 0
    CENTER = 1


class MissedIn(Enum):
    HIVE = "HIVE"
    OPS = "OPS"
    BOTH = "BOTH"
    NONE = "NONE"


class Priority(Enum):
    P1 = -1
    P2 = -2
    P3 = -3
    P4 = -4
    P5 = -5
    OTHER = -100


# TODO: what should be the correct list of categories
class Category(Enum):
    BSL = "BSL"
    API = "API"
    API_BSL = "API_BSL"
    REPORTING = "REPORTING"  # feed that affect reports that is not API or BSL
    ACTIVITY = "ACTIVITY"  # daily feed that we receive data but nothing depends on it
    TEST = "TEST"  # daily feed that we receive data but nothing depends on it
    OTHER = "OTHER"


class DQComparisonStatus(Enum):
    MATCH = 0
    MISSING = -1
    DUPLICATES = 1
    SKIPPED = -100
    RUNNING = -99
    FAILED = -98


class Trigger(Enum):
    NEW = 0
    OLD = 1
    SKIPPED = -100


class Aggregations(Enum):
    SUM = "sum"
    AVG = "avg"
    MEAN = "mean"
    MODE = "mode"
    COUNT = "count"
    MAX = "max"
    MIN = "min"
    MEDIAN = "median"
    STD = "std"
    VARIANCE = "var"
    FIRST = "first"
    LAST = "last"
    UNIQUE_COUNT = "unique_count"
    DISTINCT_COUNT = "distinct_count"
    COMPLEX = "C"  # HAS SPECIAL REQUIREMENTS


class Directions(Enum):
    LEFT = -1
    RIGHT = 1
    MID = 0
    BOTH = 2


if __name__ == "__main__":
    # print([level.name for level in DictLookupLevel])
    pass