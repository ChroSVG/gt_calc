# item_model.py
from dataclasses import dataclass

@dataclass(frozen=True) # Membuat objek tidak dapat diubah (immutable) setelah dibuat
class GrowtopiaItem:
    """
    Model data (Value Object) untuk merepresentasikan item farmable Growtopia.
    """
    name: str
    tree_rarity: int
    max_blocks_per_fruit: int
    jumlah_pohon: int
    
    def __post_init__(self):
        # Validasi dasar saat objek dibuat
        if self.tree_rarity <= 0:
            raise ValueError("Tree rarity harus lebih besar dari 0.")
        if self.max_blocks_per_fruit not in [1, 2, 3, 4]:
            raise ValueError("Max blocks per fruit harus 1, 2, 3, atau 4.")