# calculator.py
from typing import Dict, Any, Union
from utils import hitung_tree_growing_time, format_duration # Import utilitas

class GrowtopiaFarmCalculator:
    """
    Kalkulator Farming Growtopia, berfokus pada perhitungan yield.
    Mengimplementasikan Pola Encapsulation.
    """
    
    KOEFISIEN_YIELD = {1: 1, 2: 3, 3: 6, 4: 10}
    RASIO_DROP_BLOCK = 1 / 12

    def __init__(self, item_name: str, tree_rarity: int, max_blocks_per_fruit: int):
        self.item_name = item_name
        self.tree_rarity = tree_rarity
        self.block_rarity = tree_rarity 
        self.max_blocks_per_fruit = max_blocks_per_fruit

    # --- Metode Perhitungan (Internal Logic) ---
    # Metode di bawah ini dapat dianggap sebagai "Strategy Components"
    
    def _hitung_blocks_yielded(self, jumlah_pohon: int) -> int:
        """Menghitung total Blok yang dihasilkan dari panen pohon."""
        if self.max_blocks_per_fruit not in self.KOEFISIEN_YIELD:
            raise ValueError("Max Blocks per Fruit harus 1, 2, 3, atau 4.")
            
        koefisien = self.KOEFISIEN_YIELD[self.max_blocks_per_fruit]
        blocks_yielded = jumlah_pohon * (koefisien / self.max_blocks_per_fruit) * 2.5
        return int(blocks_yielded)

    def _hitung_seeds_fallen(self, jumlah_pohon: int) -> int:
        """Menghitung Benih yang jatuh langsung dari pohon."""
        seeds_fallen = jumlah_pohon * (4 / (self.tree_rarity + 12))
        return int(seeds_fallen)

    def _hitung_seeds_from_smash(self, smashed_blocks: int) -> int:
        """Menghitung Benih yang didapat dari menghancurkan Blok."""
        return int(smashed_blocks / 4)

    def _hitung_average_gems(self) -> float:
        """Menghitung rata-rata Permata dari satu Blok Penghasil Permata."""
        pembagi = 13.5 if self.block_rarity < 31 else 9
        return self.block_rarity / pembagi

    def _hitung_gem_giving_blocks(self, smashed_blocks: int) -> int:
        """Menghitung Blok yang akan menjatuhkan Permata."""
        return int(smashed_blocks * (2 / 3))

    def _hitung_total_smashed_blocks(self, blok_yielded: int) -> int:
        """Menghitung total blok yang bisa dihancurkan secara efektif (Deret Geometri)."""
        smashed_blocks = blok_yielded / (1 - self.RASIO_DROP_BLOCK)
        return int(smashed_blocks)

    # --- Metode Publik (Antarmuka) ---
    
    def hasilkan_data_mentah(self, jumlah_pohon: int) -> Dict[str, Union[int, float]]:
        """
        Metode publik utama yang mengembalikan semua hasil perhitungan dalam data mentah (numerik).
        """
        
        # A. Blok & Smash
        blok_yielded = self._hitung_blocks_yielded(jumlah_pohon)
        total_smash_efektif = self._hitung_total_smashed_blocks(blok_yielded)
        
        # B. Benih
        seeds_fallen = self._hitung_seeds_fallen(jumlah_pohon)
        seeds_from_smash = self._hitung_seeds_from_smash(total_smash_efektif)
        total_seeds_return = seeds_fallen + seeds_from_smash
        seed_return_rate = (total_seeds_return / jumlah_pohon) * 100
        
        # C. Permata
        gem_blocks = self._hitung_gem_giving_blocks(total_smash_efektif)
        avg_gems_per_block = self._hitung_average_gems()
        harvest_gems = int(jumlah_pohon * avg_gems_per_block)
        total_gems_didapat = int((gem_blocks * avg_gems_per_block) + harvest_gems)
        
        # D. Waktu Tumbuh
        grow_time_seconds = hitung_tree_growing_time(self.tree_rarity)
        
        return {
            "item_name": self.item_name,
            "jumlah_pohon": jumlah_pohon,
            "tree_rarity": self.tree_rarity,
            "max_blocks_per_fruit": self.max_blocks_per_fruit,
            "blok_yielded": blok_yielded,
            "total_smash_efektif": total_smash_efektif,
            "seeds_fallen": seeds_fallen,
            "seeds_from_smash": seeds_from_smash,
            "total_seeds_return": total_seeds_return,
            "seed_return_rate": seed_return_rate,
            "gem_blocks": gem_blocks,
            "avg_gems_per_block": avg_gems_per_block,
            "harvest_gems": harvest_gems,
            "total_gems_didapat": total_gems_didapat,
            "grow_time_seconds": grow_time_seconds
        }