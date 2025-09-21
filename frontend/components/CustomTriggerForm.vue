<template>
  <div class="form-grid">
    <h3>Custom Graphic Trigger</h3>

	<label>Graphic Label:
	  <input type="text" v-model="label" placeholder="Custom Label" />
	</label>


	<div v-if="error" class="form-error">{{ error }}</div>

    <label>Image URL:
      <input type="text" v-model="config.image_url" placeholder="https://yourhost.com/image.png" />
    </label>

    <label>Trigger Type:
      <select v-model="config.trigger_type">
        <option value="manual">Manual</option>
        <option value="subGoal">On Sub Goal</option>
        <option value="timerEnd">On Timer End</option>
        <option value="webhook">External Webhook</option>
      </select>
    </label>

    <label>Animation Type:
      <select v-model="config.animation_type">
        <option value="fade-in">Fade In</option>
        <option value="slide-left">Slide In Left</option>
        <option value="bounce">Bounce</option>
        <option value="scale-up">Scale Up</option>
      </select>
    </label>

    <label>Animation Duration (ms):
      <input type="number" v-model.number="config.animation_duration" min="100" />
    </label>

    <label>Animation Delay (ms):
      <input type="number" v-model.number="config.animation_delay" min="0" />
    </label>

    <button @click="emitSave">Save Custom Graphic</button>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
const emit = defineEmits(['save'])

const config = reactive({
  image_url: '',
  trigger_type: 'manual',
  animation_type: 'fade-in',
  animation_duration: 500,
  animation_delay: 0
})

const props = defineProps({
  existingLabels: Array
})

const label = ref('')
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