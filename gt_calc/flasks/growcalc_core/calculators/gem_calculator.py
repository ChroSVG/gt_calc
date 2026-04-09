# growcalc_core/calculators/gem_calculator.py
from ..constants import GEM_BLOCK_RATIO

class GemCalculator:
    @staticmethod
    def avg_gems_per_block(block_rarity: int) -> float:
        # sesuai logika awal: pembagi berubah berdasarkan block_rarity
        pembagi = 13.5 if block_rarity < 31 else 9
        return block_rarity / pembagi

    @staticmethod
    def gem_giving_blocks(total_smashed_blocks: int) -> int:
        return int(total_smashed_blocks * GEM_BLOCK_RATIO)
