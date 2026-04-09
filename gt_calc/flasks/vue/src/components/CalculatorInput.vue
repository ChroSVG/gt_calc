<template>
<div 
  class="p-3 rounded-lg shadow-sm border border-gray-200 cursor-pointer transition mr-2  "
    :class="{ 
      'bg-indigo-50 border-indigo-400 shadow-lg': isActive, 
      'bg-white hover:border-indigo-300': !isActive 
    }"
    @click="$emit('activate')"
  >
    <div class="flex justify-between items-center mb-2">
      <h4 class="text-base font-bold text-gray-700">Item #{{ index + 1 }}</h4> <button
        @click.stop="$emit('remove')" class="text-xs bg-red-500 hover:bg-red-600 text-white py-0.5 px-2 rounded transition" >
        Hapus
      </button>
    </div>

        <div class="space-y-2">
            <label class="block text-xs font-medium text-gray-700">Nama Item</label>
            <input
                type="text"
                v-model="item.name"
                placeholder="Chandelier"
                class="block w-full rounded-md border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 text-sm p-1.5"
            />

            <div class="grid grid-cols-3 gap-2 items-stretch mb-1">
                
                <div class="flex flex-col h-full"> 
                <label class="block text-xs font-medium text-gray-700">Rarity</label>
                <input
                    type="number"
                    v-model.number="item.tree_rarity"
                    min="1"
                    class="block w-full rounded-md border-gray-300 shadow-sm text-sm p-1.5 mt-auto" />
                </div>

                <div class="flex flex-col h-full"> 
                <label class="block text-xs font-medium text-gray-700">Max Blocks</label>
                <input
                    type="number"
                    v-model.number="item.max_blocks"
                    min="1"
                    max="4"
                    class="block w-full rounded-md border-gray-300 shadow-sm text-sm p-1.5 mt-auto" />
                </div>

                <div class="flex flex-col h-full"> 
                <label class="block text-xs font-medium text-gray-700 whitespace-nowrap">Jumlah Pohon</label>
                <input
                    type="number"
                    v-model.number="item.jumlah_pohon"
                    min="0"
                    class="block w-full rounded-md border-gray-300 shadow-sm text-sm p-1.5 mt-auto" />
                </div>

              </div>
              <div class="flex flex-col h-full"> 
          <label class="block text-xs font-medium text-gray-700">Harga Seed</label>
          <input
          type="number"
          v-model.number="item.price_seed"
          step="0.01"
          class="block w-full rounded-md border-gray-300 shadow-sm text-sm p-1.5"
          />
        </div>

        </div>

    <details class="mt-3 text-xs text-gray-600"> <summary class="cursor-pointer hover:text-indigo-600 font-medium">Opsi Tambahan</summary>
        <div class="mt-2 space-y-2 p-2 bg-gray-50 rounded-md">
           
            <label class="block text-xs font-medium text-gray-700">Kategori (opsional)</label>
            <input
              type="text"
              v-model="item.category"
              placeholder="farmable, rare tree"
              class="block w-full rounded-md border-gray-300 shadow-sm text-sm p-1.5"
            />
            <label class="block text-xs font-medium text-gray-700">Catatan</label>
            <textarea
              v-model="item.note"
              rows="1" class="block w-full rounded-md border-gray-300 shadow-sm text-sm p-1.5"
            ></textarea>
        </div>
    </details>
  </div>
</template>

<script setup>
import { defineProps, defineEmits } from 'vue';

const props = defineProps({
  item: Object,
  index: Number,
  isActive: Boolean, // Prop baru
});

const emit = defineEmits(['remove', 'activate']); // Event baru
</script>