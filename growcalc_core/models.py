# growcalc_core/models.py
from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class GrowtopiaItem:
    name: str
    tree_rarity: int
    max_blocks_per_fruit: int
    jumlah_pohon: int
    
        # ===== ATRIBUT BARU =====
    price_seed: float = 0.0
    price_block: float = 0.0
    price_gem: float = 0.0
    category: str = ""
    note: str = ""

    def __post_init__(self):
        if self.tree_rarity <= 0:
            raise ValueError("tree_rarity harus > 0")
        if self.max_blocks_per_fruit not in (1,2,3,4):
            raise ValueError("max_blocks_per_fruit harus salah satu dari 1,2,3,4")
        if self.jumlah_pohon < 0:
            raise ValueError("jumlah_pohon harus >= 0")

@dataclass
class FarmingResult:
    item_name: str
    jumlah_pohon: int
    tree_rarity: int
    max_blocks_per_fruit: int

    blok_yielded: int = 0
    total_smash_efektif: int = 0
    seeds_fallen: int = 0
    seeds_from_smash: int = 0
    total_seeds_return: int = 0
    seed_return_rate: float = 0.0
    gem_blocks: int = 0
    avg_gems_per_block: float = 0.0
    harvest_gems: int = 0
    total_gems_didapat: int = 0
    grow_time_seconds: int = 0

    def to_dict(self):
        return self.__dict__
