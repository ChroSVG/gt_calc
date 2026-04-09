# utils.py
import math

def format_duration(total_seconds: int) -> str:
    """
    Menerjemahkan total detik menjadi string durasi dinamis 
    (Tahun, Bulan, Hari, Jam, Menit, Detik), menghilangkan unit nol.
    Menggunakan konstanta waktu rata-rata.
    """
    if total_seconds <= 0:
        return "0 Detik"

    # Konstanta waktu rata-rata (untuk perkiraan durasi):
    DETIK_PER_TAHUN = 31557600  # 365.25 hari * 86400
    DETIK_PER_BULAN = 2629800   # (365.25 / 12) * 86400
    DETIK_PER_HARI = 86400
    DETIK_PER_JAM = 3600
    DETIK_PER_MENIT = 60

    years, total_seconds = divmod(total_seconds, DETIK_PER_TAHUN)
    months, total_seconds = divmod(total_seconds, DETIK_PER_BULAN)
    days, total_seconds = divmod(total_seconds, DETIK_PER_HARI)
    hours, total_seconds = divmod(total_seconds, DETIK_PER_JAM)
    minutes, total_seconds = divmod(total_seconds, DETIK_PER_MENIT)
    seconds = total_seconds # Sisa dari pembagian menit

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
    if seconds > 0: 
        time_parts.append(f"{seconds} Detik")

    return " ".join(time_parts)

def hitung_tree_growing_time(tree_rarity: int) -> int:
    """
    Menghitung waktu tumbuh pohon berdasarkan Tree Rarity (dalam detik).
    Rumus: Waktu Tumbuh (detik) = Tree Rarity * (Tree Rarity^2 + 30)
    """
    return tree_rarity * (tree_rarity ** 2 + 30)