import { ref } from 'vue'

export const manualTimer = ref(3600)
export const isPaused = ref(false)

export const addTime = async (seconds) => {
  manualTimer.value += seconds
  await fetch('http://127.0.0.1:5000/add_time', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ seconds })
  })
}

export const subtractTime = async (seconds) => {
  manualTimer.value = Math.max(0, manualTimer.value - seconds)
  await fetch('http://127.0.0.1:5000/subtract_time', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ seconds })
  })
}

export const pauseTimer = async () => {
  isPaused.value = true
  await fetch('http://127.0.0.1:5000/pause_timer', { method: 'POST' })
}

export const resumeTimer = async () => {
  isPaused.value = false
  await fetch('http://127.0.0.1:5000/resume_timer', { method: 'POST' })
}

export const resetTimer = async () => {
  manualTimer.value = 3600
  await fetch('http://127.0.0.1:5000/reset_timer', { method: 'POST' })
}