<template>
  <div class="subathon-rules">
    <!-- Step 1: Subscription Mode -->
    <section class="step">
      <h3>Step 1</h3>
      <p class="step-description">
        Choose between a fixed amount of time per sub, or add variety by splitting the percentage chance between different time options.
      </p>

      <div class="sub-mode-selector">
        <label>
          <input type="radio" value="fixed" v-model="subMode" />
          Fixed Time
        </label>
        <label>
          <input type="radio" value="random" v-model="subMode" />
          Weighted Random
        </label>
      </div>

      <div v-if="subMode === 'fixed'" class="fixed-time-config">
        <label>
          Time per Subscription (seconds):
          <input type="number" v-model.number="fixedSubTime" min="0" />
        </label>
      </div>

      <div v-if="subMode === 'random'" class="weighted-config">
		  <div v-if="subLogic.length === 0" class="empty-warning">
			No rules defined yet. Click "Add Rule" to get started.
		  </div>

		  <div
			v-for="(rule, index) in subLogic"
			:key="index"
			class="sub-logic-row"
		  >
			<label>
			  Time (sec)
			  <input type="number" v-model.number="rule.time" min="0" />
			</label>
			<label>
			  Chance (%)
			  <input type="number" v-model.number="rule.chance" min="0" max="100" step="0.1" />
			</label>
			<button type="button" @click="removeSubLogic(index)">Remove</button>
		  </div>

		  <button type="button" @click="addSubLogic()">Add Rule</button>
		</div>

		<p v-if="subMode === 'random'" :style="{ color: isChanceValid ? '#42b883' : 'red' }">
			Total chance: {{ totalChance.toFixed(1) }}% {{ isChanceValid ? '✓' : '— must equal 100%' }}
		</p>

		<button
		  :class="['apply-btn', { 'disabled-btn': subMode === 'random' && !isChanceValid }]"
		  :disabled="subMode === 'random' && !isChanceValid"
		  @click="submitSubMode"
		>
		  Save Subscription Settings
		</button>

    </section>

    <!-- Step 2: Mass Gift Rules -->
    <section class="step">
      <h3>Step 2</h3>
      <p class="step-description">
        Add a specified amount of time when someone donates a chosen number of subs.
      </p>

      <div class="threshold-grid">
        <div
          v-for="(rule, index) in massGiftThresholds"
          :key="index"
          class="threshold-row"
        >
          <label>
            Threshold (subs)
            <input type="number" v-model.number="rule.threshold" min="1" />
          </label>
          <label>
            Time Added (sec)
            <input type="number" v-model.number="rule.time" min="0" />
          </label>
          <button type="button" @click="removeRule(index)">Remove</button>
        </div>
        <button type="button" @click="addRule">Add Rule</button>
      </div>

      <button class="apply-btn" type="button" @click="submitMassGiftThresholds">
        Save Mass Gift Rules
      </button>
    </section>

    <!-- Step 3: Event Time Configuration -->
    <section class="step">
      <h3>Step 3</h3>
      <p class="step-description">
        Select what other events add time!
      </p>

      <div class="event-config-panel">
        <div v-for="event in eventConfig" :key="event.key" class="event-row">
		  <div class="event-control">
			<label class="event-toggle">
			  <input type="checkbox" v-model="event.enabled" />
			  {{ event.label }}
			</label>
			<select
			  v-model="event.time"
			  :disabled="!event.enabled"
			  class="event-dropdown"
			>
			  <option v-for="t in timeOptions" :key="t" :value="t">
				{{ t }} seconds
			  </option>
			</select>
		  </div>
		</div>


		<div class="event-footer">
		  <button class="apply-btn" @click="submitEventConfig">
			Save Event Settings
		  </button>
		</div>

      </div>
    </section>
	<section class="step summary-section">
	  <h3>Summary</h3>
	  <ul class="summary-list">
		<li><strong>Subscription Mode:</strong>
		  <template v-if="subMode === 'fixed'">
			<p>Fixed Time per Sub: {{ fixedSubTime }}s</p>
		  </template>

		  <template v-else-if="subMode === 'random'">
			<p>Expected Time per Sub: {{ expectedTime.toFixed(1) }}s</p>
			<ul>
			  <li v-for="(rule, index) in subLogic" :key="index">
				{{ rule.time }}s → {{ rule.chance }}%
			  </li>
			</ul>
		  </template>
		</li>

		<li><strong>Mass Gift Rules:</strong>
		  <ul>
			<li v-for="rule in massGiftThresholds" :key="rule.threshold">
			  {{ rule.threshold }} subs → +{{ rule.time }} sec
			</li>
		  </ul>
		</li>

		<li><strong>Event Triggers:</strong>
		  <ul>
			<li v-for="event in activeEvents" :key="event.key">
			  {{ event.label }} → +{{ event.time }} sec
			</li>
		  </ul>
		</li>
	  </ul>
	</section>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'


const subMode = ref('fixed')
const fixedSubTime = ref(30)

import {
  subLogic,
  addSubLogic,
  removeSubLogic,
  submitSubLogic,
  isChanceValid,
  expectedTime
} from '../composables/useSubLogic'

import {
  massGiftThresholds,
  addRule,
  removeRule,
  submitMassGiftThresholds
} from '../composables/useMassGiftRules'

import { useEventTimes } from '@composables/useEventTimes.js'

const {
  eventConfig,
  timeOptions,
  submitEventConfig,
  activeEvents
} = useEventTimes()


function submitSubMode() {
  if (subMode.value === 'random') {
    submitSubLogic().catch(err => alert(err.message))
  } else {
    console.log('Fixed mode:', fixedSubTime.value)
  }
}

watch(subMode, (newMode) => {
  if (newMode === 'random' && subLogic.value.length === 0) {
    subLogic.value.push({ time: 30, chance: 100 })
  }
})

const totalChance = computed(() => {
  return subLogic.value.reduce((sum, rule) => {
    const chance = typeof rule.chance === 'number' ? rule.chance : parseFloat(rule.chance)
    return sum + (isNaN(chance) ? 0 : chance)
  }, 0)
})

console.log('isChanceValid:', isChanceValid)
</script>

<style>
@import "../styles/subathonrules.css";
</style>