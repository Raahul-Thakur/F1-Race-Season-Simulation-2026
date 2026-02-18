from collections import deque
from dataclasses import dataclass, field
from typing import Dict, Iterable


@dataclass
class DriverFormState:
    window: int = 5
    history: Dict[str, deque] = field(default_factory=dict)

    def update(self, finish_order: Iterable[str]) -> Dict[str, float]:
        order_list = list(finish_order)
        grid_size = len(order_list)
        scores: Dict[str, float] = {}

        for pos, driver_id in enumerate(order_list, start=1):
            if driver_id not in self.history:
                self.history[driver_id] = deque(maxlen=self.window)
            self.history[driver_id].append(pos)

        for driver_id, positions in self.history.items():
            avg_pos = sum(positions) / len(positions)
            scores[driver_id] = (grid_size + 1) - avg_pos

        return scores


def initialize_form(drivers: Iterable[str]) -> Dict[str, float]:
    return {driver_id: 0.0 for driver_id in drivers}
