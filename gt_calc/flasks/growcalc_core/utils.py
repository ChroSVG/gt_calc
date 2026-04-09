# growcalc_core/utils.py
def format_duration(total_seconds: int) -> str:
    if total_seconds <= 0:
        return "0 Detik"
    DETIK_PER_TAHUN = 31557600
    DETIK_PER_BULAN = 2629800
    DETIK_PER_HARI = 86400
    DETIK_PER_JAM = 3600
    DETIK_PER_MENIT = 60

    years, total_seconds = divmod(total_seconds, DETIK_PER_TAHUN)
    months, total_seconds = divmod(total_seconds, DETIK_PER_BULAN)
    days, total_seconds = divmod(total_seconds, DETIK_PER_HARI)
    hours, total_seconds = divmod(total_seconds, DETIK_PER_JAM)
    minutes, total_seconds = divmod(total_seconds, DETIK_PER_MENIT)
    seconds = total_seconds

    parts = []
    if years: parts.append(f"{years} Tahun")
    if months: parts.append(f"{months} Bulan")
    if days: parts.append(f"{days} Hari")
    if hours: parts.append(f"{hours} Jam")
    if minutes: parts.append(f"{minutes} Menit")
    if seconds: parts.append(f"{seconds} Detik")

    return " ".join(parts)

def hitung_tree_growing_time(tree_rarity: int) -> int:
    return tree_rarity * (tree_rarity ** 2 + 30)
