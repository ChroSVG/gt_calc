# growcalc_core/calculators/yield_calculator.py
from ..constants import KOEFISIEN_YIELD
from typing import Union

class YieldCalculator:
    @staticmethod
    def blocks_yielded(jumlah_pohon: int, max_blocks_per_fruit: int) -> int:
        if max_blocks_per_fruit not in KOEFISIEN_YIELD:
            raise ValueError("max_blocks_per_fruit invalid")
        koef = KOEFISIEN_YIELD[max_blocks_per_fruit]
        blocks = jumlah_pohon * (koef / max_blocks_per_fruit) * 2.5
        return int(blocks)
