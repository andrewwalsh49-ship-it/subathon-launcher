import { ref, computed, onMounted, watch } from 'vue'
import { style } from '@composables/useStylingControls'

export const timer = ref(3600)

onMounted(() => {
  setInterval(() => {
    if (timer.value > 0) timer.value--
  }, 1000)
})

const fontMap = {
  'Roboto': `'Roboto', sans-serif`,
  'Montserrat': `'Montserrat', sans-serif`,
  'Oswald': `'Oswald', sans-serif`,
  'Bebas Neue': `'Bebas Neue', cursive`,
  'Lobster': `'Lobster', cursive`,
  'Anton': `'Anton', sans-serif`,
  'Orbitron': `'Orbitron', sans-serif`,
  'Raleway': `'Raleway', sans-serif`,
  'Arial': 'Arial, sans-serif',
  'Courier New': `'Courier New', monospace`,
  'Georgia': 'Georgia, serif',
  'Verdana': 'Verdana, sans-serif'
}

export const formattedTime = computed(() => {
  const hrs = Math.floor(timer.value / 3600)
  const mins = Math.floor((timer.value % 3600) / 60)
  const secs = timer.value % 60
  return `${hrs.toString().padStart(2, '0')}:${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`
})

export const computedStyle = computed(() => {
  return {
    fontSize: typeof style.font_size === 'number' ? `${style.font_size}px` : style.font_size,
    color: style.text_color,
    backgroundColor: style.transparent_bg ? 'transparent' : style.bg_color,
    fontFamily: fontMap[style.font_family] || style.font_family,
    textAlign: style.alignment,
    borderRadius: `${style.border_radius}px`,
    boxShadow: style.box_shadow ? '0 0 10px rgba(0,0,0,0.5)' : 'none',
    textShadow: style.text_outline
      ? `0 0 2px ${style.outline_color}, 0 0 2px ${style.outline_color}`
      : 'none',
    border: style.border_enabled
      ? `${style.border_width}px ${style.border_style} ${style.border_color}`
      : 'none',
	padding: `${style.padding}px`
  }
})

export const isPulsing = computed(() => {
  if (style.force_pulse) return true;

  // Only apply threshold logic if pulse is enabled
  const [minutes, seconds] = formattedTime.value.split(':').map(Number);
  const totalSeconds = minutes * 60 + seconds;
  return style.pulse_enabled && totalSeconds <= style.pulse_threshold;
});
