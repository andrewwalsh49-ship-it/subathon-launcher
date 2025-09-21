<template>
  <div class="leaderboard-preview" :style="previewStyle">
    <div class="leaderboard-heading">Top Gifters</div>
    <div v-for="index in config.max_entries" :key="index" class="gifter-entry">
      {{ index }}. Gifter {{ index }} — {{ 60 - index * 3 }} gifts
    </div>
  </div>
</template>

<script setup>
defineProps({ graphic: Object })
const config = graphic.config

const previewStyle = {
  fontSize: config.max_entries <= 5 ? '24px' : config.max_entries <= 10 ? '18px' : '14px',
  color: config.text_color,
  backgroundColor: config.transparent_bg ? 'transparent' : config.bg_color,
  border: config.show_border ? `2px ${config.border_style} ${config.border_color}` : 'none',
  padding: '1rem',
  borderRadius: '6px'
}
</script>