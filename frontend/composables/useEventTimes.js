// frontend/composables/useEventTimes.js
import { ref, computed } from 'vue'

export function useEventTimes() {
  const eventConfig = ref([
    { key: 'follow', label: 'Follow', time: 15, enabled: true },
    { key: 'tip', label: 'Tip (per dollar)', time: 30, enabled: true },
    { key: 'raid', label: 'Raid', time: 45, enabled: true },
    { key: 'bits', label: 'Bits', time: 1, enabled: true },
    { key: 'cheer', label: 'Cheer', time: 20, enabled: true }
  ])

  const timeOptions = [0, 15, 30, 45, 60, 90, 120]

  const activeEvents = computed(() =>
    Array.isArray(eventConfig.value)
      ? eventConfig.value.filter(e => e && e.enabled)
      : []
  )

  const submitEventConfig = async () => {
    const payload = {}
    if (Array.isArray(eventConfig.value)) {
      eventConfig.value.forEach(event => {
        if (event.enabled) {
          payload[`${event.key}_time`] = event.time
        }
      })
    }

    try {
      await fetch('http://127.0.0.1:5000/set_event_times', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })
    } catch (err) {
      console.error('Failed to submit event config:', err)
    }
  }

  return {
    eventConfig,
    timeOptions,
    activeEvents,
    submitEventConfig
  }
}