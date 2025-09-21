<template>
  <div class="custom-thumbnail">
    <img :src="graphic.config.image_url" alt="Custom Graphic" />
  </div>
</template>

<script setup>
defineProps({ graphic: Object })
</script>

<style scoped>
.custom-thumbnail img {
  width: 100%;
  max-height: 120px;
  object-fit: contain;
  border-radius: 4px;
}
</style>