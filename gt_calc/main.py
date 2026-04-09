# main.py (Modifikasi)
from calculator import GrowtopiaFarmCalculator
from utils import format_duration
from item_model import GrowtopiaItem # Import model baru

# ... (Fungsi cetak_laporan_ke_konsol tetap sama) ...
def cetak_laporan_ke_konsol(item_data: dict, hasil_mentah: dict):
    """
    Memformat data mentah hasil perhitungan menjadi laporan yang rapi untuk dicetak.
    """
    item_name = hasil_mentah['item_name']
    jumlah_pohon = hasil_mentah['jumlah_pohon']
    
    print("=" * 60)
    print(f"             Laporan Farming {item_name.upper()} ({jumlah_pohon} Pohon)")
    print("=" * 60)

    # Memformat dan mencetak hasil
    laporan = {
        "Item": item_name,
        "Jumlah Pohon": jumlah_pohon,
        "Tree Rarity": hasil_mentah['tree_rarity'],
        "Max Blocks per Fruit": hasil_mentah['max_blocks_per_fruit'],
        "-------------------": "-------------------",
        "1. Hasil Blok (Yielded)": f"{hasil_mentah['blok_yielded']:,} blok",
        "2. Total Smashed Blocks (Termasuk Drop Berulang)": f"{hasil_mentah['total_smash_efektif']:,} blok",
        "3. Benih dari Panen Pohon (Seeds Fallen)": f"{hasil_mentah['seeds_fallen']:,} benih",
        "4. Benih dari Hancurkan Blok (Seeds from Smash)": f"{hasil_mentah['seeds_from_smash']:,} benih",
        "5. Total Benih yang Didapat Kembali": f"{hasil_mentah['total_seeds_return']:,} benih",
        "6. Tingkat Pengembalian Benih (Return Rate)": f"{hasil_mentah['seed_return_rate']:.2f}%",
        "7. Blok Penghasil Permata (Gem-giving Blocks)": f"{hasil_mentah['gem_blocks']:,} blok",
        "8. Rata-rata Gems per Blok": f"{hasil_mentah['avg_gems_per_block']:.4f} Gems",
        "9. Total Permata Harvest (Dari Pohon)": f"{hasil_mentah['harvest_gems']:,} Gems",
        "10. Total Permata yang Didapat": f"{hasil_mentah['total_gems_didapat']:,} Gems",
        "11. Waktu Tumbuh Pohon": format_duration(hasil_mentah['grow_time_seconds']),
    }
    
    for key, value in laporan.items():
        # Menambahkan pemisah ribuan pada nilai numerik untuk keterbacaan
        print(f"{key:<50} : {value}")
if __name__ == "__main__":
    
    # --- DATA ITEM SEKARANG BERUPA INSTANCE CLASS ---
    # Item 1: CHANDELIER
    item_chandy = GrowtopiaItem(
        name="Chandelier",
        tree_rarity=86,
        max_blocks_per_fruit=2,
        jumlah_pohon=2645,
    )
    
    # Item 2: LAVA
    item_lava = GrowtopiaItem(
        name="Lava",
        tree_rarity=1,
        max_blocks_per_fruit=1,
        jumlah_pohon=1000,
    )
    
    # 1. Proses Item Chandelier
    chandy_calc = GrowtopiaFarmCalculator(
        item_name=item_chandy.name, 
        tree_rarity=item_chandy.tree_rarity, 
        max_blocks_per_fruit=item_chandy.max_blocks_per_fruit
    )
    data_chandy = chandy_calc.hasilkan_data_mentah(jumlah_pohon=item_chandy.jumlah_pohon)
    cetak_laporan_ke_konsol(item_chandy, data_chandy)
    
    print("\n" + "=" * 60 + "\n")

    # 2. Proses Item Lava
    lava_calc = GrowtopiaFarmCalculator(
        item_name=item_lava.name, 
        tree_rarity=item_lava.tree_rarity, 
        max_blocks_per_fruit=item_lava.max_blocks_per_fruit
    )
    data_lava = lava_calc.hasilkan_data_mentah(jumlah_pohon=item_lava.jumlah_pohon)
    cetak_laporan_ke_konsol(item_lava, data_lava)