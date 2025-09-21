<template>
  <div class="kick-subcount-box" :style="boxStyle">
    Kick Subs: {{ config.kick_subcount }}{{ config.kick_subgoal ? ' / ' + config.kick_subgoal : '' }}
  </div>
</template>

<script setup>
defineProps({ graphic: Object })
const config = graphic.config

const boxStyle = {
  fontSize: config.kick_subcount_size + 'px',
  color: config.kick_subcount_color,
  backgroundColor: config.kick_subcount_transparent ? 'transparent' : config.kick_subcount_bg,
  border: config.kick_subcount_border ? '2px solid ' + config.kick_subcount_color : 'none',
  padding: '0.5rem',
  borderRadius: '6px',
  textAlign: 'center'
}
</script>