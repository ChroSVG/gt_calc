# growcalc_core/calculators/time_calculator.py
from ..utils import hitung_tree_growing_time

class TimeCalculator:
    @staticmethod
    def grow_time_seconds(tree_rarity: int) -> int:
        return hitung_tree_growing_time(tree_rarity)
