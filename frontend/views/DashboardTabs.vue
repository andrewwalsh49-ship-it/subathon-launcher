<template>
  <div class="tabs-container">
    <div class="tab-buttons">
      <button
        v-for="tab in tabs"
        :key="tab"
        :class="{ active: tab === activeTab }"
        @click="activeTab = tab"
      >
        {{ tab }}
      </button>
    </div>

    <div class="tab-content">
      <component :is="tabComponents[activeTab]" />
    </div>
  </div>
</template>

<script setup>
import { tabs, activeTab, tabComponents } from '@composables/useDashboardTabs.js'
import '@styles/dashboardtabs.css'
</script>