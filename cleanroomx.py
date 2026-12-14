from dataclasses import dataclass
from typing import Iterable

@dataclass
class Room:
    name: str
    length_m: float
    width_m: float
    height_m: float
    ach: float
    sensible_load_kw: float
    target_pressure_pa: float

    def validate(self):
        if min(self.length_m, self.width_m, self.height_m, self.ach) <= 0:
            raise ValueError(f"{self.name}: dimensions and ACH must be positive")
        if self.sensible_load_kw < 0:
            raise ValueError(f"{self.name}: sensible load cannot be negative")

    @property
    def volume_m3(self):
        return self.length_m * self.width_m * self.height_m

    @property
    def airflow_m3_h(self):
        return self.volume_m3 * self.ach

    @property
    def airflow_l_s(self):
        return self.airflow_m3_h / 3.6

    @property
    def specific_load_w_m2(self):
        area = self.length_m * self.width_m
        return self.sensible_load_kw * 1000 / area


def pressure_cascade_check(rooms: Iterable[Room]):
    ordered = sorted(rooms, key=lambda r: r.target_pressure_pa, reverse=True)
    checks = []
    for high, low in zip(ordered, ordered[1:]):
        checks.append({'from_room': high.name, 'to_room': low.name,
                       'pressure_difference_pa': high.target_pressure_pa-low.target_pressure_pa,
                       'positive_cascade': high.target_pressure_pa > low.target_pressure_pa})
    return checks