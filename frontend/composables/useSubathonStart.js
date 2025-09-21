import { ref } from 'vue'
import { style } from './useStylingControls'
import { eventTimes } from './useEventTimes'
import { mode, fixedTime, logicRows } from './useSubscriptionLogic'
import { selectedEvents, topContributors, totalSubsGraphic } from './useGraphicsPanel'

export const channelId = ref('')
export const jwtToken = ref('')

export async function startTimer() {
  try {
    await fetch('http://127.0.0.1:5000/set_styling', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(style)
    })

    await fetch('http://127.0.0.1:5000/set_event_times', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(eventTimes)
    })

    if (mode.value === 'fixed') {
      await fetch('http://127.0.0.1:5000/set_event_times', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ sub_time: fixedTime.value })
      })
    } else {
      await fetch('http://127.0.0.1:5000/set_sub_logic', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ sub_logic: logicRows.value })
      })
    }

    await fetch('http://127.0.0.1:5000/set_graphics', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        selected_events: selectedEvents.value,
        top_contributors: topContributors.value,
        subs_graphic: totalSubsGraphic.value
      })
    })

    const res = await fetch('http://127.0.0.1:5000/start_timer', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        channel_id: channelId.value,
        jwt_token: jwtToken.value
      })
    })

    const data = await res.json()
    alert(data.message || 'Subathon launched successfully!')
  } catch (err) {
    alert('Error launching subathon')
    console.error(err)
  }
}