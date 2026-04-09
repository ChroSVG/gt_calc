class GrowtopiaFarmCalculator:
    """
    Kalkulator Farming Growtopia menggunakan Beastly Formula untuk 
    menghitung potensi hasil panen (yield), benih, dan permata.
    """
    
    def __init__(self, item_name, tree_rarity, max_blocks_per_fruit):
        """
        Inisialisasi kalkulator dengan properti item.
        Diasumsikan Block Rarity SAMA DENGAN Tree Rarity untuk item farmable (umum).
        """
        self.item_name = item_name
        self.tree_rarity = tree_rarity
        self.block_rarity = tree_rarity # Sesuai asumsi umum item farmable
        self.max_blocks_per_fruit = max_blocks_per_fruit
        self.koefisien_yield = {1: 1, 2: 3, 3: 6, 4: 10}
        self.rasio_drop_block = 1 / 12  # Rasio # Blocks = # Blocks Smashed / 12

    # --- Bagian 1: Menghitung Hasil Blok (Blocks Yielded) ---

    def hitung_blocks_yielded(self, jumlah_pohon):
        """
        Menghitung total Blok yang dihasilkan dari panen pohon (sebelum dihancurkan).
        Rumus: # Trees * (Koefisien / Max Blocks per Fruit) * 2.5
        """
        if self.max_blocks_per_fruit not in self.koefisien_yield:
            raise ValueError("Max Blocks per Fruit harus 1, 2, 3, atau 4.")
            
        koefisien = self.koefisien_yield[self.max_blocks_per_fruit]
        
        # Perhitungan Blocks Yielded (Blok Hasil Panen)
        blocks_yielded = jumlah_pohon * (koefisien / self.max_blocks_per_fruit) * 2.5
        
        return int(blocks_yielded)

    # --- Bagian 2: Menghitung Hasil Benih (Seed Return) ---
    
    def hitung_seeds_fallen(self, jumlah_pohon):
        """
        Menghitung rata-rata Benih yang jatuh langsung dari pohon (Seeds Fallen from Trees).
        Rumus: # Trees * 4 / (Tree Rarity + 12)
        """
        seeds_fallen = jumlah_pohon * (4 / (self.tree_rarity + 12))
        return int(seeds_fallen)

    def hitung_seeds_from_smash(self, smashed_blocks):
        """
        Menghitung rata-rata Benih yang didapat dari menghancurkan Blok Hasil Panen.
        Rumus: # Seeds = # Blocks Smashed / 4
        """
        seeds_from_smash = smashed_blocks / 4
        return int(seeds_from_smash)

    # --- Bagian 3: Menghitung Total Gems ---
    
    def hitung_average_gems(self):
        """
        Menghitung rata-rata Permata yang didapat dari satu Blok Penghasil Permata.
        Rumus bersyarat: Rarity < 31 (pembagi 13.5) atau Rarity > 30 (pembagi 9)
        """
        if self.block_rarity < 31:
            pembagi = 13.5
        else:
            pembagi = 9
            
        return self.block_rarity / pembagi

    def hitung_gem_giving_blocks(self, smashed_blocks):
        """
        Menghitung rata-rata Blok yang akan menjatuhkan Permata.
        Rumus: # Blocks Smashed * (2 / 3)
        """
        return smashed_blocks * (2 / 3)

    # --- Bagian 4: Menghitung Total Blok Hancur Efektif (Deret Geometri) ---
    
    def hitung_total_smashed_blocks(self, blok_yielded):
        """
        Menghitung total blok yang bisa dihancurkan secara efektif (termasuk drop berulang).
        Rumus Deret Geometri: Total = N / (1 - r), dengan r = 1/12
        """
 
        smashed_blocks = blok_yielded / (1 - self.rasio_drop_block)
        return int(smashed_blocks)
    def hitung_tree_growing_time(self):
        """
        Menghitung waktu tumbuh pohon berdasarkan Tree Rarity.
        Rumus: Waktu Tumbuh (detik) = Tree Rarity * 30
        """
        grow_time_seconds = self.tree_rarity *(self.tree_rarity ** 2 + 30)
        return grow_time_seconds
    def format_tree_growing_time(self, growtime_in_seconds):
        """
        Menerjemahkan waktu tumbuh pohon dalam format yang lebih mudah dibaca.
        Contoh: 1 Jam 30 Menit 45 Detik atau 1 Tahun 2 Bulan 3 Hari 4 Jam 5 Menit 6 Detik
        """
        years, growtime_in_seconds = divmod(growtime_in_seconds, 31536000)
        months, growtime_in_seconds = divmod(growtime_in_seconds, 2592000)
        days, growtime_in_seconds = divmod(growtime_in_seconds, 86400)
        hours, growtime_in_seconds = divmod(growtime_in_seconds, 3600)
        minutes, growtime_in_seconds = divmod(growtime_in_seconds, 60)

        time_parts = []
        if years > 0:
            time_parts.append(f"{years} Tahun")
        if months > 0:
            time_parts.append(f"{months} Bulan")
        if days > 0:
            time_parts.append(f"{days} Hari")
        if hours > 0:
            time_parts.append(f"{hours} Jam")
        if minutes > 0:
            time_parts.append(f"{minutes} Menit")
        if growtime_in_seconds > 0:
            time_parts.append(f"{growtime_in_seconds} Detik")

        return " ".join(time_parts)
    # --- Metode Utama: Menghasilkan Laporan Lengkap ---

    def hasilkan_laporan(self, jumlah_pohon):
        
        # A. Hitung Blok Hasil Panen (Yielded)
        blok_yielded = self.hitung_blocks_yielded(jumlah_pohon)
        
        # B. Hitung Total Blok Hancur Efektif (Gross Smash)
        total_smash_efektif = self.hitung_total_smashed_blocks(blok_yielded)
        # total_smash_efektif = self.total_bagi_blocks(blok_yielded)
        
        # C. Hitung Hasil Benih
        seeds_fallen = self.hitung_seeds_fallen(jumlah_pohon)
        seeds_from_smash = self.hitung_seeds_from_smash(total_smash_efektif)
        total_seeds_return = seeds_fallen + seeds_from_smash
        
        # D. Hitung Hasil Permata
        gem_blocks = self.hitung_gem_giving_blocks(total_smash_efektif)
        avg_gems_per_block = self.hitung_average_gems()
        harvest_gems = int(jumlah_pohon * avg_gems_per_block)
        total_gems_didapat = int((gem_blocks * avg_gems_per_block) + harvest_gems)
        
        # E. Hitung Tingkat Pengembalian Benih (Seed Return Rate)
        seed_return_rate = (total_seeds_return / jumlah_pohon) * 100

        # F. Format Laporan
        laporan = {
            "Item": self.item_name,
            "Jumlah Pohon": jumlah_pohon,
            "Tree Rarity": self.tree_rarity,
            "Max Blocks per Fruit": self.max_blocks_per_fruit,
            "-------------------": "-------------------",
            "1. Hasil Blok (Yielded)": f"{blok_yielded} blok",
            "2. Total Smashed Blocks (Termasuk Drop Berulang)": f"{total_smash_efektif} blok",
            "3. Benih dari Panen Pohon (Seeds Fallen)": f"{seeds_fallen} benih",
            "4. Benih dari Hancurkan Blok (Seeds from Smash)": f"{seeds_from_smash} benih",
            "5. Total Benih yang Didapat Kembali": f"{total_seeds_return} benih",
            "6. Tingkat Pengembalian Benih (Return Rate)": f"{seed_return_rate:.2f}%",
            "7. Blok Penghasil Permata (Gem-giving Blocks)": f"{gem_blocks} blok",
            "8. Rata-rata Gems per Blok": f"{avg_gems_per_block:.4f} Gems",
            "9. Total Permata Harvest": f"{harvest_gems} Gems",
            "10. Total Permata yang Didapat": f"{total_gems_didapat} Gems",
            "11. Waktu Tumbuh Pohon": self.format_tree_growing_time(self.hitung_tree_growing_time()),
        }
        
        return laporan


    