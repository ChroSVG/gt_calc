# growcalc_core/calculators/seed_calculator.py
from ..constants import RATIO_DROP_BLOCK, BLOCK_SEED_DIVISOR
import math

class SeedCalculator:
    @staticmethod
    def seeds_fallen(jumlah_pohon: int, tree_rarity: int) -> int:
        return int(jumlah_pohon * (4 / (tree_rarity + 12)))

    @staticmethod
    def total_smashed_blocks(blok_yielded: int) -> int:
        # memperhitungkan drop berulang berdasarkan rasio
        if RATIO_DROP_BLOCK >= 1:
            return blok_yielded
        smashed = blok_yielded / (1 - RATIO_DROP_BLOCK)
        return int(smashed)

    @staticmethod
    def seeds_from_smash(smashed_blocks: int) -> int:
        return int(smashed_blocks / BLOCK_SEED_DIVISOR)
