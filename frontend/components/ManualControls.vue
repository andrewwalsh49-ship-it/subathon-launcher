<template>
  <div class="manual-panel">
    <h2>Manual Controls</h2>
    <div class="control-buttons">
      <button @click="addTime(60)">➕ Add 1 Minute</button>
      <button @click="subtractTime(30)">➖ Subtract 30 Seconds</button>
      <button @click="pauseTimer">⏸️ Pause</button>
      <button @click="resumeTimer">▶️ Resume</button>
      <button @click="resetTimer">🔄 Reset</button>
    </div>
  </div>
</template>

<script setup>
import {
  addTime,
  subtractTime,
  pauseTimer,
  resumeTimer,
  resetTimer
} from '@composables/useManualControls'
</script>

<style scoped src="@styles/manualcontrols.css"></style>