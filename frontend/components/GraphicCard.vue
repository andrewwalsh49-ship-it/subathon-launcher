<template>
  <div class="graphic-card">
    <h4>{{ graphic.label }}</h4>
    <p>Type: {{ graphic.type }}</p>
    <code>{{ graphic.url }}</code>
    <button @click="copyUrl">Copy URL</button>
    <button @click="$emit('edit', graphic)">Edit</button>
    <button @click="$emit('delete', graphic.label)">Delete</button>
  </div>
</template>

<script setup>
const props = defineProps({ graphic: Object })

function copyUrl() {
  navigator.clipboard.writeText(props.graphic.url)
}
</script>

<script setup>
import { computed } from 'vue'
import SubcountPreview from './previews/SubcountPreview.vue'
import LeaderboardPreview from './previews/LeaderboardPreview.vue'
import CustomTriggerPreview from './previews/CustomTriggerPreview.vue'


const { graphic } = defineProps()

const previewComponent = computed(() => {
  switch (props.graphic.type) {
    case 'subcount': return SubcountPreview
    case 'leaderboard': return LeaderboardPreview
    case 'custom': return CustomTriggerPreview
    default: return null
  }
})
</script>