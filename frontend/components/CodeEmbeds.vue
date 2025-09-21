<template>
  <div class="code-embeds-container">
    <h2>Browser Source Embed</h2>
    <p>Use this URL in OBS or StreamElements to display your graphics overlay:</p>

    <div class="embed-box">
      <code>{{ embedUrl }}</code>
      <button @click="copyEmbed">Copy</button>
    </div>

    <p class="embed-note">
      Paste this into a browser source. Recommended size: 1920×1080 or match your overlay layout.
    </p>
  </div>
</template>

<script setup>
import { useCodeEmbeds } from '@composables/useCodeEmbeds.js'

const { embedUrl, copyEmbed } = useCodeEmbeds()
</script>

<style scoped src="@styles/codeembeds.css"></style>