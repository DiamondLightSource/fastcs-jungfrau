import enum

# Seconds between attempts to load the detector
# config while the detector is unreachable
DETECTOR_RETRY_PERIOD = 30.0

# Seconds between attempts to connect to
# the receiver while it is unavailable
RECEIVER_RETRY_PERIOD = 30.0


class OnOffEnum(enum.IntEnum):
    Off = 0
    On = 1
