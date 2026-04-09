# growcalc_core/orchestrator.py
import logging
from .models import FarmingResult, GrowtopiaItem
from .calculators.yield_calculator import YieldCalculator
from .calculators.seed_calculator import SeedCalculator
from .calculators.gem_calculator import GemCalculator
from .calculators.time_calculator import TimeCalculator

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

class GrowtopiaFarmCalculator:
    def __init__(self, item: GrowtopiaItem):
        self.item = item

    def calculate(self) -> FarmingResult:
        item = self.item
        res = FarmingResult(
            item_name=item.name,
            jumlah_pohon=item.jumlah_pohon,
            tree_rarity=item.tree_rarity,
            max_blocks_per_fruit=item.max_blocks_per_fruit
        )

        if item.jumlah_pohon == 0:
            logger.warning("jumlah_pohon = 0, hasil akan nol")
            return res

        # A: yield
        blok_yielded = YieldCalculator.blocks_yielded(item.jumlah_pohon, item.max_blocks_per_fruit)
        res.blok_yielded = blok_yielded

        # B: smash total
        total_smash = SeedCalculator.total_smashed_blocks(blok_yielded)
        res.total_smash_efektif = total_smash

        # C: seeds
        seeds_fallen = SeedCalculator.seeds_fallen(item.jumlah_pohon, item.tree_rarity)
        seeds_from_smash = SeedCalculator.seeds_from_smash(total_smash)
        res.seeds_fallen = seeds_fallen
        res.seeds_from_smash = seeds_from_smash
        res.total_seeds_return = seeds_fallen + seeds_from_smash
        res.seed_return_rate = (res.total_seeds_return / item.jumlah_pohon) * 100 if item.jumlah_pohon else 0.0

        # D: gems
        gem_blocks = GemCalculator.gem_giving_blocks(total_smash)
        avg_gems = GemCalculator.avg_gems_per_block(item.tree_rarity)
        harvest_gems = int(item.jumlah_pohon * avg_gems)
        total_gems = int((gem_blocks * avg_gems) + harvest_gems)

        res.gem_blocks = gem_blocks
        res.avg_gems_per_block = avg_gems
        res.harvest_gems = harvest_gems
        res.total_gems_didapat = total_gems

        # E: waktu tumbuh
        res.grow_time_seconds = TimeCalculator.grow_time_seconds(item.tree_rarity)

        logger.info("Perhitungan selesai untuk item=%s", item.name)
        return res
