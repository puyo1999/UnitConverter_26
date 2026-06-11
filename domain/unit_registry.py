from domain.length_unit import LengthUnit


class UnitRegistry:
    def register(self, unit: LengthUnit) -> None:
        ...

    def get(self, name: str) -> LengthUnit:
        ...

    def all_units(self) -> list[LengthUnit]:
        ...
