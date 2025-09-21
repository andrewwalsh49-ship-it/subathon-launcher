<template>
  <div class="embeds-panel">
    <h2>Code Embeds</h2>
    <p>Copy the HTML snippets below to use in OBS or StreamElements.</p>
    <div class="embed-box">
      <label>Timer Embed:</label>
      <textarea readonly>&lt;iframe src="http://localhost:5000/timer" /&gt;</textarea>
    </div>
    <div class="embed-box">
      <label>Top Contributor Embed:</label>
      <textarea readonly>&lt;iframe src="http://localhost:5000/top" /&gt;</textarea>
    </div>
  </div>
</template>

<script setup>
// You can dynamically generate embed URLs later
</script>

<style scoped src="@styles/codeembeds.css"></style>