# aggregator.py
from typing import List, Dict
from .models import FarmingResult

class FarmResultAggregator:
    @staticmethod
    def summarize(results: List[FarmingResult]) -> Dict[str, float]:

        summary = {
            "total_pohon": 0,
            "total_blok": 0,
            "total_smash": 0,
            "total_seeds": 0,
            "total_gems": 0,
            "total_harvest_gems": 0,
            "avg_seed_return_rate": 0,
        }

        if not results:
            return summary

        for r in results:
            summary["total_pohon"] += r.jumlah_pohon
            summary["total_blok"] += r.blok_yielded
            summary["total_smash"] += r.total_smash_efektif
            summary["total_seeds"] += r.total_seeds_return
            summary["total_gems"] += r.total_gems_didapat
            summary["total_harvest_gems"] += r.harvest_gems

        summary["avg_seed_return_rate"] = sum(r.seed_return_rate for r in results) / len(results)

        return summary
