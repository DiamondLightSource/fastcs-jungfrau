import enum

# Seconds between attempts to load the detector
# config while the detector is unreachable
DETECTOR_RETRY_PERIOD = 30.0

# Seconds between attempts to connect to the receiver while it is
# unavailable, and between checks that it is still there once connected
RECEIVER_RETRY_PERIOD = 10.0

# Seconds between reads of receiver parameters (e.g. the JSON header)
RECEIVER_PARAM_UPDATE_PERIOD = 2.0


class OnOffEnum(enum.IntEnum):
    Off = 0
    On = 1
