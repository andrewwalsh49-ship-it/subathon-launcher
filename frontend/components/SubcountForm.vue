<template>
  <div class="form-grid">
    <h3>Kick Subcount Display</h3>

	<label>Graphic Label:
	  <input type="text" v-model="label" placeholder="Sub Count Label" />
	</label>


	<div v-if="error" class="form-error">{{ error }}</div>

    <label>Subs Given During Subathon:
      <input type="number" v-model.number="style.kick_subcount" min="0" />
    </label>

    <label>Sub Goal (optional):
      <input type="number" v-model.number="style.kick_subgoal" min="1" />
    </label>

    <label>Text Size (px):
      <input type="number" v-model.number="style.kick_subcount_size" min="10" max="100" />
    </label>

    <label>Text & Border Color:
      <input type="color" v-model="style.kick_subcount_color" />
    </label>

    <label>Background Color:
      <input type="color" v-model="style.kick_subcount_bg" />
    </label>

    <label class="checkbox-row">
      <input type="checkbox" v-model="style.kick_subcount_border" />
      Show Border
    </label>

    <label class="checkbox-row">
      <input type="checkbox" v-model="style.kick_subcount_transparent" />
      Transparent Background
    </label>

    <div class="kick-subcount-box" :style="boxStyle">
      Kick Subs: {{ style.kick_subcount }}{{ style.kick_subgoal ? ' / ' + style.kick_subgoal : '' }}
    </div>

    <button @click="emitSave">Save Subcount Graphic</button>
  </div>
</template>

<script setup>
import { reactive, computed, ref } from 'vue'
const emit = defineEmits(['save'])

const style = reactive({
  kick_subcount: 0,
  kick_subgoal: null,
  kick_subcount_size: 24,
  kick_subcount_color: '#ffffff',
  kick_subcount_bg: '#000000',
  kick_subcount_border: true,
  kick_subcount_transparent: false
})

const boxStyle = computed(() => ({
  fontSize: style.kick_subcount_size + 'px',
  color: style.kick_subcount_color,
  border: style.kick_subcount_border ? '2px solid ' + style.kick_subcount_color : 'none',
  backgroundColor: style.kick_subcount_transparent ? 'transparent' : style.kick_subcount_bg,
  padding: '0.5rem',
  borderRadius: '6px',
  textAlign: 'center',
  marginTop: '1rem'
}))

const label = ref('')

const props = defineProps({
  existingLabels: Array
})

const error = ref('')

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
</script>

<style scoped src="@styles/graphicspanel.css"></style>
