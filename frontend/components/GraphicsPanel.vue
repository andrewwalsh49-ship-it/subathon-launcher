<template>
  <div class="graphics-panel">
    <!-- Created Graphics Section -->
    <div class="graphics-created">
      <h3>Created Graphics</h3>
      <div class="graphics-grid">
        <GraphicCard
          v-for="graphic in savedGraphics"
          :key="graphic.id"
          :graphic="graphic"
          @edit="editGraphic(graphic)"
          @delete="deleteGraphic(graphic.label)"
        />
      </div>
    </div>

    <!-- New Graphics Section -->
    <div class="graphics-new">
      <h3>Add New Graphic</h3>

      <!-- Subcount Accordion -->
      <h4 class="form-heading">Subcount</h4>
      <div class="accordion-section">
        <button @click="showSubcountForm = !showSubcountForm">
          {{ showSubcountForm ? 'Hide Subcount Form' : 'Add Subcount Graphic' }}
        </button>
        <transition name="fade">
          <SubcountForm
            v-if="showSubcountForm"
            :existingLabels="savedGraphics.map(g => g.label)"
            @save="handleSave('subcount', $event)"
          />
        </transition>
      </div>

      <!-- Leaderboard Accordion -->
      <h4 class="form-heading">Leaderboard</h4>
      <div class="accordion-section">
        <button @click="showLeaderboardForm = !showLeaderboardForm">
          {{ showLeaderboardForm ? 'Hide Leaderboard Form' : 'Add Leaderboard Graphic' }}
        </button>
        <transition name="fade">
          <LeaderboardForm
            v-if="showLeaderboardForm"
            :existingLabels="savedGraphics.map(g => g.label)"
            @save="handleSave('leaderboard', $event)"
          />
        </transition>
      </div>

      <!-- Custom Trigger Accordion -->
      <h4 class="form-heading">Custom Graphic</h4>
      <div class="accordion-section">
        <button @click="showCustomTriggerForm = !showCustomTriggerForm">
          {{ showCustomTriggerForm ? 'Hide Custom Trigger Form' : 'Add Custom Trigger Graphic' }}
        </button>
        <transition name="fade">
          <CustomTriggerForm
            v-if="showCustomTriggerForm"
            :existingLabels="savedGraphics.map(g => g.label)"
            @save="handleSave('custom', $event)"
          />
        </transition>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

// Modular form components
import SubcountForm from '@components/SubcountForm.vue'
import LeaderboardForm from '@components/LeaderboardForm.vue'
import CustomTriggerForm from '@components/CustomTriggerForm.vue'

// Display card for saved graphics
import GraphicCard from '@components/GraphicCard.vue'

const savedGraphics = ref([])

const editGraphic = (graphic) => {
  // Optional: populate form with graphic data
}

const showSubcountForm = ref(false)
const showLeaderboardForm = ref(false)
const showCustomTriggerForm = ref(false)

function handleSave(_, graphic) {
  const publicUrl = `${import.meta.env.VITE_PUBLIC_URL}/graphics/render?label=${encodeURIComponent(graphic.label)}`
  savedGraphics.value.unshift({
    ...graphic,
    id: Date.now(),
    url: publicUrl
  })

  showSubcountForm.value = false
  showLeaderboardForm.value = false
  showCustomTriggerForm.value = false
}

savedGraphics.value = Object.entries(profiles).map(([label, config]) => ({
  label,
  config,
  type: detectTypeFromConfig(config),
  id: Date.now() + Math.random(),
  url: `${import.meta.env.VITE_PUBLIC_URL}/graphics/render?label=${encodeURIComponent(label)}`
}))

function detectTypeFromConfig(config) {
  if ('kick_subcount' in config) return 'subcount'
  if ('max_entries' in config) return 'leaderboard'
  if ('image_url' in config) return 'custom'
  return 'unknown'
}

async function deleteGraphic(label) {
  try {
    await fetch(`/graphics/profile/${encodeURIComponent(label)}`, {
      method: 'DELETE'
    })
    savedGraphics.value = savedGraphics.value.filter(g => g.label !== label)
  } catch (err) {
    console.error('Failed to delete graphic:', err)
  }
}
</script>

<style scoped src="@styles/graphicspanel.css"></style>