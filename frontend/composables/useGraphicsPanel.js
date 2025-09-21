import { ref, reactive } from 'vue'

export const selectedEvents = ref(['follow', 'tip', 'raid'])
export const topContributors = ref([])
export const totalSubsGraphic = ref('default')


export const saveGraphicsConfig = async () => {
  await fetch('http://127.0.0.1:5000/set_graphics', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      selected_events: selectedEvents.value,
      top_contributors: topContributors.value,
      subs_graphic: totalSubsGraphic.value
    })
  })
}

export const graphicConfig = reactive({
  image_url: '',
  trigger_type: 'manual',
  animation_type: 'fade-in',
  animation_duration: 800,
  animation_delay: 0
})

export const generateGraphicCode = () => {
  const {
    image_url,
    animation_type,
    animation_duration,
    animation_delay,
    trigger_type
  } = graphicConfig

  const css = `
<style>
@keyframes ${animation_type} {
  0% { opacity: 0; transform: translateY(20px); }
  100% { opacity: 1; transform: translateY(0); }
}
.${animation_type} {
  animation: ${animation_type} ${animation_duration}ms ease-out ${animation_delay}ms forwards;
}
</style>
`

  const html = `
<img id="customGraphic" src="${image_url}" style="display:none;" />

<script>
function triggerGraphic() {
  const el = document.getElementById('customGraphic');
  el.style.display = 'block';
  el.classList.add('${animation_type}');
}
${trigger_type === 'manual' ? 'triggerGraphic();' : '// Call triggerGraphic() when your event fires'}
</script>
`

  return css + html
}