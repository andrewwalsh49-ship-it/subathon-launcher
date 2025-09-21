import { ref, computed } from 'vue'

export const subLogic = ref([
  { time: 30, chance: 100 }
])

export const addSubLogic = () => {
  subLogic.value.push({
    label: '',
    time: 60,
    chance: 0
  })
}

export const removeSubLogic = (index) => {
  subLogic.value.splice(index, 1)
}

export const isChanceValid = computed(() => {
  const total = subLogic.value.reduce((sum, rule) => {
    const chance = typeof rule.chance === 'number' ? rule.chance : parseFloat(rule.chance)
    return sum + (isNaN(chance) ? 0 : chance)
  }, 0)

  return Math.abs(total - 100) < 0.01
})

export const submitSubLogic = async () => {
  if (!isChanceValid.value) {
    throw new Error('Total chance must equal 100%')
  }

  await fetch('http://127.0.0.1:5000/set_sub_logic', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ sub_logic: subLogic.value })
  })
}

export const expectedTime = computed(() => {
  return subLogic.value.reduce((sum, rule) => {
    const time = typeof rule.time === 'number' ? rule.time : parseFloat(rule.time)
    const chance = typeof rule.chance === 'number' ? rule.chance : parseFloat(rule.chance)
    return sum + (isNaN(time) || isNaN(chance) ? 0 : time * (chance / 100))
  }, 0)
})