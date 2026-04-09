<template>
  <div v-if="result" class="bg-white p-6 rounded-lg shadow-xl h-full overflow-y-auto">
    <h2 class="text-xl font-bold text-indigo-700 mb-4">
      ✅ Hasil Farming — {{ result.item_name }} ({{ formatNumber(result.jumlah_pohon) }} pohon)
    </h2>
    <div class="space-y-3">
      <div class="text-sm border-b pb-2">
        <span class="font-medium text-gray-600">Rarity:</span>
        <span class="float-right font-semibold">{{ result.tree_rarity || '-' }}</span>
      </div>
      <div class="text-sm border-b pb-2">
        <span class="font-medium text-gray-600">Max Blocks/Fruit:</span>
        <span class="float-right font-semibold">{{ result.max_blocks_per_fruit || '-' }}</span>
      </div>

      <div class="bg-indigo-50 p-3 rounded-md">
        <div class="text-base font-semibold text-indigo-800">1. Blok (Yielded)</div>
        <div class="text-2xl font-extrabold text-indigo-900 mt-1">
          {{ formatNumber(result.blok_yielded) }}
          <span class="text-sm font-normal">blok</span>
        </div>
      </div>
      <div class="text-sm border-b pb-2">
        <span class="font-medium text-gray-600">2. Total Smashed Blocks:</span>
        <span class="float-right font-semibold text-gray-800">{{ formatNumber(result.total_smash_efektif) }} blok</span>
      </div>

      <h3 class="text-lg font-semibold text-gray-700 pt-2 border-t mt-4">Detail Benih</h3>
      <div class="text-sm border-b pb-2">
        <span class="font-medium text-gray-600">3. Benih dari Panen:</span>
        <span class="float-right font-semibold text-gray-800">{{ formatNumber(result.seeds_fallen) }} benih</span>
      </div>
      <div class="text-sm border-b pb-2">
        <span class="font-medium text-gray-600">4. Benih dari Smash:</span>
        <span class="float-right font-semibold text-gray-800">{{ formatNumber(result.seeds_from_smash) }} benih</span>
      </div>
      <div class="text-sm border-b pb-2">
        <span class="font-medium text-gray-600">5. Total Benih Kembali:</span>
        <span class="float-right font-bold text-green-700">
            {{ formatNumber(result.total_seeds_return) }} benih
        </span>
      </div>
      <div class="text-sm border-b pb-2">
        <span class="font-medium text-gray-600">6. Return Rate:</span>
        <span class="float-right font-bold text-green-700">
            {{ (result.seed_return_rate || 0).toFixed(2) }} %
        </span>
      </div>
      
      <h3 class="text-lg font-semibold text-gray-700 pt-2 border-t mt-4">Detail Gems</h3>
      <div class="text-sm border-b pb-2">
        <span class="font-medium text-gray-600">7. Gem-giving Blocks:</span>
        <span class="float-right font-semibold text-gray-800">{{ formatNumber(result.gem_blocks) }} blok</span>
      </div>
      <div class="text-sm border-b pb-2">
        <span class="font-medium text-gray-600">9. Harvest Gems (Pohon):</span>
        <span class="float-right font-semibold text-gray-800">{{ formatNumber(result.harvest_gems) }} gems</span>
      </div>
      
      <div class="bg-yellow-50 p-3 rounded-md">
        <div class="text-base font-semibold text-yellow-800">10. Total Gems</div>
        <div class="text-2xl font-extrabold text-yellow-900 mt-1">
          {{ formatNumber(result.total_gems_didapat) }}
          <span class="text-sm font-normal">gems</span>
        </div>
      </div>
      <div class="text-sm border-b pb-2">
        <span class="font-medium text-gray-600">8. Avg Gems / Block:</span>
        <span class="float-right font-semibold text-gray-800">
            {{ (result.avg_gems_per_block || 0).toFixed(4) }} gems
        </span>
      </div>

      <div class="text-sm pt-2 border-t border-dashed mt-4">
        <span class="font-medium text-gray-600">11. Waktu Tumbuh:</span>
        <span class="float-right font-semibold text-gray-800">{{ result.grow_time_readable || '-' }}</span>
      </div>
    </div>
  </div>
  <div v-else class="h-full flex items-center justify-center bg-white p-6 rounded-lg shadow-xl">
    <p class="text-gray-500 italic">Klik item input di sebelah kiri untuk melihat hasil kalkulasi.</p>
  </div>
</template>

<script setup>
import { defineProps } from 'vue'; 

const props = defineProps({
  result: Object,
});

// Utility function to format numbers
const formatNumber = (num) => {
  if (num === undefined || num === null || isNaN(num)) return 0;
  return new Intl.NumberFormat('id-ID', { maximumFractionDigits: 0 }).format(num);
};
</script>