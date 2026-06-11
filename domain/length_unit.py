from typing import Protocol


class LengthUnit(Protocol):
    @property
    def name(self) -> str: ...

    def to_meter(self, value: float) -> float: ...
