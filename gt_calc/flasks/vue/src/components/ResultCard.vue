<template>
  <div class="card">
    <h3>{{ res.item_name }}</h3>

    <p><b>Blok Yielded:</b> {{ res.blok_yielded }}</p>
    <p><b>Total Smash:</b> {{ res.total_smash_efektif }}</p>
    <p><b>Total Seeds:</b> {{ res.total_seeds_return }}</p>
    <p><b>Return Rate:</b> {{ res.seed_return_rate.toFixed(2) }}%</p>
    <p><b>Total Gems:</b> {{ res.total_gems_didapat }}</p>
    <p><b>Grow Time:</b> {{ res.grow_time_readable }}</p>
  </div>
</template>

<script>
export default { props: ["res"] }
</script>

<style>
.card {
  border: 1px solid #ddd;
  padding: 15px;
  margin-bottom: 12px;
  border-radius: 8px;
}
</style>
