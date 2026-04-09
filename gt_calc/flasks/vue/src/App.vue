<template>
  <div class="h-screen bg-gray-100 p-4 sm:p-6 lg:p-8 flex flex-col overflow-hidden">
    
    <header class="mb-6 flex justify-between items-center">
      <div>
        <h1 class="text-3xl font-extrabold text-gray-900">🌳 Farm Calculator GT</h1>
        <p class="text-gray-500 mt-1 text-sm">Hasil diperbarui otomatis (via API).</p>
      </div>
      
      <div class="flex flex-wrap gap-4 text-sm bg-white p-3 rounded-lg shadow-sm">
        <div class="text-xs flex items-center">
        <span class="font-medium text-gray-600 mr-1">Gems Rate:</span>
        <span class="font-bold text-indigo-700">
          <input type="number" step="1" v-model.number="gemRate" class="block w-full rounded-md border-gray-300 shadow-sm text-sm p-1.5">
        </span>
      </div>
      </div>
      <div class="flex flex-wrap gap-4 text-sm bg-white p-3 rounded-lg shadow-sm">
        <div class="text-xs">
          <span class="font-medium text-gray-600">Items:</span>
          <span class="font-bold text-indigo-700 ml-1">{{ items.length }}</span>
        </div>
        <div class="text-xs">
          <span class="font-medium text-gray-600">Total Seed:</span>
          <span class="font-bold text-indigo-700 ml-1">{{ formatNumber(totalPohon) }}</span>
        </div>
        <div class="text-xs">
          <span class="font-medium text-gray-600">Total Punch:</span>
          <span class="font-bold text-indigo-700 ml-1">{{ formatNumber(totalSeedCost) }} WL</span>
        </div>
        <div class="text-xs">
          <span class="font-medium text-gray-600">Total Gems:</span>
          <span class="font-bold text-indigo-700 ml-1">{{ formatNumber(totalGems) }} Gems</span>
        </div>
        <div class="text-xs">
          <span class="font-medium text-gray-600">Est. Seed Cost:</span>
          <span class="font-bold text-indigo-700 ml-1">{{ formatNumber(totalSeedCost) }} WL</span>
        </div>
        <div class="text-xs">
          <span class="font-medium text-gray-600">Est. Seed Cost:</span>
          <span class="font-bold text-indigo-700 ml-1">{{ formatNumber(totalSeedCost) }} WL</span>
        </div>
      </div>
    </header>

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6 flex-grow min-h-0">
      
      <div class="lg:col-span-2 flex flex-col min-h-0">
        <div 
          id="itemsContainer" 
class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mb-4 bg-white p-4 rounded-lg shadow-lg overflow-y-auto flex-grow scrollbar-hidden "        >
          <CalculatorInput
            v-for="(item, index) in items"
            :key="item.id"
            :item="item"
            :index="index"
            :is-active="item.id === activeItemId"
            @remove="removeItem(item.id)"
            @activate="setActiveItem(item.id)"
          />
        <div 
    class="p-3 rounded-lg shadow-sm border border-gray-200 cursor-pointer transition mr-2 justify-center flex items-center "
    @click="addItem" 
    >
        <button
          class="bg-green-500 hover:bg-green-600 text-white font-bold py-2 px-4 rounded transition"
          >
          + Tambah Item
          </button>
      </div>
        </div>
        <div class="mt-4 flex justify-between items-center">
          <span v-if="isLoading" class="text-sm text-indigo-600 font-medium">
            <span class="animate-pulse">Loading...</span>
          </span>
          <span v-else class="text-sm text-gray-600 italic">
              Perhitungan sudah selesai.
          </span>
        </div>
      </div>

    <div class="lg:col-span-1 min-h-0 ">
    <ResultSidebar :result="activeResult" class="h-full" />
</div>
    </div>
    

    <div v-if="error" class="fixed bottom-4 left-4 p-3 bg-red-500 text-white rounded-md shadow-lg z-50">
        Error: {{ error }}
    </div>
  </div>
</template>

<script setup>
// ... (Bagian Script Setup tetap sama)
import { ref, computed, watch, onMounted } from 'vue';
import CalculatorInput from './components/CalculatorInput.vue';
import ResultSidebar from './components/ResultSidebar.vue';
import axios from 'axios';
import { debounce } from 'lodash-es'; 

// API Configuration
const API_URL = 'http://127.0.0.1:5000/api/calculate'; 

// STATE MANAGEMENT
let nextId = 1;
const defaultItem = () => ({
  id: nextId++,
  name: 'Chandelier',
  tree_rarity: 86,
  max_blocks: 2,
  jumlah_pohon: 1000,
  price_seed: 0,
  category: '',
  note: '',
});

const items = ref([defaultItem()]);
const calculatedResults = ref([]);
const isLoading = ref(false);
const error = ref(null);
const activeItemId = ref(items.value[0].id); // Default ke item pertama
const lastDisplayedResult = ref(null); 
const gemRate = ref(1000); // Tambahkan state untuk gem rate
// COMPUTED PROPERTIES (TETAP SAMA)
const activeResult = computed(() => {
    let currentResult = null;

    if (activeItemId.value !== null) {
        const result = calculatedResults.value.find(res => res.id === activeItemId.value);
        
        if (result) {
            currentResult = result;
        } else {
            const activeItem = items.value.find(item => item.id === activeItemId.value);
            // Tambahkan nilai default untuk mencegah error toFixed() saat loading
            currentResult = activeItem ? { 
                item_name: activeItem.name || `Item #${activeItem.id}`, 
                jumlah_pohon: activeItem.jumlah_pohon,
                seed_return_rate: 0,
                avg_gems_per_block: 0 
            } : null;
        }
    } 
    
    if (currentResult) {
        lastDisplayedResult.value = currentResult;
    }

    return lastDisplayedResult.value;
});

const totalPohon = computed(() => {
  return items.value.reduce((sum, item) => sum + (item.jumlah_pohon || 0), 0);
});

const totalSeedCost = computed(() => {
  return items.value.reduce((sum, item) => sum + (item.price_seed || 0) * (item.jumlah_pohon || 0), 0);
});
const totalGems = computed(() => {
  return calculatedResults.value.reduce((sum, result) => sum + result.total_gems_didapat, 0);
});


// UTILITY (TETAP SAMA)
const formatNumber = (num) => {
  return new Intl.NumberFormat('id-ID').format(num);
};

// LOGIC: Fetch Data from API (TETAP SAMA)
const fetchResults = async () => {
  // Hanya jalankan jika ada item untuk dikirim
  if (items.value.length === 0) return;

  isLoading.value = true;
  error.value = null;
  
  const payload = items.value.map(item => ({
    id: item.id, 
    name: item.name,
    tree_rarity: item.tree_rarity,
    max_blocks: item.max_blocks,
    jumlah_pohon: item.jumlah_pohon,
  }));

  try {
    const response = await axios.post(API_URL, { items: payload });
    // Asumsi API mengembalikan array of result objects
    // Kita tambahkan ID agar bisa dicocokkan dengan input
    calculatedResults.value = response.data.map((result, index) => ({
        ...result,
        id: payload[index].id 
    }));
  } catch (err) {
    console.error("Gagal mengambil data dari API:", err);
    error.value = "Koneksi ke server gagal atau terjadi kesalahan perhitungan.";
    calculatedResults.value = [];
  } finally {
    isLoading.value = false;
  }
};

// DEBOUNCE & WATCHER (TETAP SAMA)
const debouncedFetchResults = debounce(fetchResults, 500);

watch(
  items, 
  () => {
    debouncedFetchResults();
  }, 
  { deep: true }
);

onMounted(() => {
    fetchResults();
});


// METHODS (TETAP SAMA)
const setActiveItem = (id) => {
    if (activeItemId.value === id) {
        activeItemId.value = null; 
    } else {
        activeItemId.value = id;
    }
};

const addItem = () => {
    const newItem = {
        ...defaultItem(),
        id: nextId++,
        name: '',
        jumlah_pohon: 0,
        tree_rarity: 1,
    };
    items.value.push(newItem);
    setActiveItem(newItem.id);
};

const removeItem = (id) => {
    items.value = items.value.filter(item => item.id !== id);

    if (activeItemId.value === id && items.value.length > 0) {
        activeItemId.value = items.value[0].id;
    } else if (items.value.length === 0) {
        activeItemId.value = null;
    }
};
</script>

<style scoped>
/* --- UTILITY UNTUK MENGHILANGKAN SCROLLBAR --- */

/* Menghilangkan Scrollbar untuk Webkit (Chrome, Safari, Edge) */
.scrollbar-hidden::-webkit-scrollbar {
    display: none;
    width: 0 !important; /* Tambahan untuk memastikan lebar nol */
    height: 0 !important;
}

/* Menghilangkan Scrollbar untuk IE, Edge (lama), dan Firefox */
.scrollbar-hidden {
    -ms-overflow-style: none;  /* IE and Edge */
    scrollbar-width: none;  /* Firefox */
}
</style>