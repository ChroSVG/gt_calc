<template>
  <div class="card">
    <div class="header">
      <h3>Item #{{ index + 1 }}</h3>
      <button v-if="index > 0" class="btn-remove" @click="$emit('remove', index)">Hapus</button>
    </div>

    <label>Nama Item
      <input v-model="item.name">
    </label>

    <label>Tree Rarity
      <input type="number" v-model.number="item.tree_rarity">
    </label>

    <label>Max Blocks per Fruit
      <select v-model.number="item.max_blocks_per_fruit">
        <option :value="1">1</option>
        <option :value="2">2</option>
        <option :value="3">3</option>
        <option :value="4">4</option>
      </select>
    </label>

    <label>Jumlah Pohon
      <input type="number" v-model.number="item.jumlah_pohon">
    </label>

    <label>Harga Seed
      <input type="number" step="0.01" v-model.number="item.price_seed">
    </label>

    <label>Kategori
      <input v-model="item.category">
    </label>

    <label>Catatan
      <textarea v-model="item.note"></textarea>
    </label>

  </div>
</template>

<script>
export default {
  props: ["item", "index"]
}
</script>

<style>
.card {
  border: 1px solid #ddd;
  padding: 15px;
  border-radius: 8px;
  background: #fafafa;
  margin-bottom: 15px;
}
.header {
  display: flex;
  justify-content: space-between;
}
.btn-remove {
  background: #dc3545;
  color: white;
  border: none;
  padding: 5px 10px;
  cursor:pointer;
}
</style>
