"""
AttributeIO that adds or removes the "raw" field in the receiver JSON header.
"""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from fastcs.attributes import AttributeIO, AttributeIORef, AttrR, AttrW
from fastcs.datatypes import DType_T
from slsdet import Jungfrau

from fastcs_jungfrau.common import (
    RECEIVER_PARAM_UPDATE_PERIOD,
    OnOffEnum,
)


@dataclass
class RawModeAttributeIORef(AttributeIORef):
    update_period: float | None = RECEIVER_PARAM_UPDATE_PERIOD


class RawModeAttributeIO(AttributeIO[DType_T, RawModeAttributeIORef]):
    def __init__(self, detector: Jungfrau, receiver_connected: Callable[[], bool]):
        self.detector = detector
        # Any receiver access before rx_hostname is set makes slsdet log an
        # error, so the receiver is only accessed once the controller has
        # connected to it
        self._receiver_connected = receiver_connected
        super().__init__()

    async def update(self, attr: AttrR):
        if not self._receiver_connected():
            # Attribute remains at last known value
            return
        # Read the whole header rather than rx_jsonpara["raw"], which makes the
        # receiver return an error when the key is absent
        try:
            json_additional_header = self.detector.rx_jsonaddheader
        except RuntimeError:
            # Receiver unavailable, attribute remains at last known value
            return
        # A list is returned if the modules' headers differ
        header_list = (
            json_additional_header
            if isinstance(json_additional_header, list)
            else [json_additional_header]
        )
        raw_mode = all("raw" in dict(header) for header in header_list)
        await attr.update(OnOffEnum.On if raw_mode else OnOffEnum.Off)

    async def send(self, attr: AttrW, value: Any):
        if not self._receiver_connected():
            raise RuntimeError("Cannot set raw mode: Receiver is not connected")
        # An empty string removes the field from the JSON header
        try:
            self.detector.rx_jsonpara["raw"] = "true" if value else ""
        except RuntimeError as error:
            raise RuntimeError(
                "Cannot set raw mode: Failed to update receiver. "
                "Is slsReceiver running and connected?"
            ) from error
        if isinstance(attr, AttrR):
            await self.update(attr)
