<template>
  <div class="form-grid">
    <h3>Top Gifters Leaderboard</h3>

	<label>Graphic Label:
	  <input type="text" v-model="label" placeholder="Top Gifters" />
	</label>


	<div v-if="error" class="form-error">{{ error }}</div>


    <label>Max Entries:
      <input type="number" v-model.number="style.max_entries" min="1" max="10" />
    </label>

    <label>Text Color:
      <input type="color" v-model="style.text_color" />
    </label>

    <label>Background Color:
      <input type="color" v-model="style.bg_color" />
    </label>

    <label class="checkbox-row">
      <input type="checkbox" v-model="style.transparent_bg" />
      Transparent Background
    </label>

    <label class="checkbox-row">
      <input type="checkbox" v-model="style.show_border" />
      Show Border
    </label>

    <label>Border Color:
      <input type="color" v-model="style.border_color" />
    </label>

    <label>Border Style:
      <select v-model="style.border_style">
        <option value="solid">Solid</option>
        <option value="dashed">Dashed</option>
        <option value="dotted">Dotted</option>
        <option value="double">Double</option>
        <option value="groove">Groove</option>
      </select>
    </label>

    <div class="leaderboard-preview" :style="previewStyle">
      <div class="leaderboard-heading">Top Gifters</div>
      <div v-for="index in style.max_entries" :key="index" class="gifter-entry">
        {{ index }}. Gifter {{ index }} — {{ 60 - index * 3 }} gifts
      </div>
    </div>

    <button @click="emitSave">Save Leaderboard Graphic</button>
  </div>
</template>

<script setup>
import { reactive, computed, ref } from 'vue'
const emit = defineEmits(['save'])

const style = reactive({
  max_entries: 5,
  text_color: '#ffffff',
  bg_color: '#000000',
  transparent_bg: false,
  show_border: true,
  border_color: '#ffffff',
  border_style: 'solid'
})

const previewStyle = computed(() => ({
  width: '100%',
  maxWidth: '240px',
  height: `${style.max_entries * 2.4 + 2.5 + 0.5}rem`,
  display: 'flex',
  flexDirection: 'column',
  alignItems: 'center',
  justifyContent: 'flex-start',
  fontSize: style.max_entries <= 5 ? '24px' : style.max_entries <= 10 ? '18px' : '14px',
  color: style.text_color,
  border: style.show_border ? `2px ${style.border_style} ${style.border_color}` : 'none',
  backgroundColor: style.transparent_bg ? 'transparent' : style.bg_color
}))

function emitSave() {
  const trimmed = label.value.trim()

  if (!trimmed) {
    error.value = 'Label is required.'
    return
  }

  if (props.existingLabels.includes(trimmed)) {
    error.value = 'Label must be unique.'
    return
  }

  if (trimmed.length > 50) {
    error.value = 'Label must be under 50 characters.'
    return
  }

  error.value = ''
  emit('save', {
    type: 'subcount',
    label: trimmed,
    config: { ...style }
  })
}

const label = ref('')
const config = reactive({
  max_entries: 5,
  text_color: '#ffffff',
  bg_color: '#000000',
  show_border: true,
  border_style: 'solid',
  border_color: '#ffffff',
  transparent_bg: false
})

const props = defineProps({
  existingLabels: Array
})

const error = ref('')

</script>

<style scoped src="@styles/graphicspanel.css"></style>