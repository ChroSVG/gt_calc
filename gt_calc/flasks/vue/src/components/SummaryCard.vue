<template>
  <div class="card">
    <p><b>Total Pohon:</b> {{ summary.total_pohon }}</p>
    <p><b>Total Blok:</b> {{ summary.total_blok }}</p>
    <p><b>Total Smash:</b> {{ summary.total_smash }}</p>
    <p><b>Total Seeds:</b> {{ summary.total_seeds }}</p>
    <p><b>Total Gems:</b> {{ summary.total_gems }}</p>
    <p><b>Avg Seed Return Rate:</b> {{ summary.avg_seed_return_rate.toFixed(2) }}%</p>
  </div>
</template>

<script>
export default { props: ["summary"] }
</script>

<style>
.card {
  border: 1px solid #ccc;
  padding: 15px;
  border-radius: 8px;
}
</style>
