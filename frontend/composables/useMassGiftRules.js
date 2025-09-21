import { ref } from 'vue'

export const massGiftThresholds = ref([
  { threshold: 5, time: 300 },
  { threshold: 10, time: 600 }
])

export const addRule = () => {
  massGiftThresholds.value.push({ threshold: 1, time: 60 })
}

export const removeRule = (index) => {
  massGiftThresholds.value.splice(index, 1)
}

export const submitMassGiftThresholds = async () => {
  await fetch('http://127.0.0.1:5000/set_mass_gift_thresholds', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ rules: massGiftThresholds.value })
  })
}
