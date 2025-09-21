import { reactive } from 'vue'

// === General Styling ===
export const style = reactive({
  font_size: "32px",
  text_color: "#ffeb3b",
  bg_color: "#1e1e1e",
  alignment: "center",
  font_family: "Roboto",
  transparent_bg: false,
  border_radius: 12,
  box_shadow: true,
  text_outline: false,
  outline_color: "#000000",
  border_enabled: false,
  border_color: '#ffffff',
  border_width: 2,
  border_style: 'solid',
  padding: 8,
  pulse_enabled: false,
  pulse_threshold: 60,
  force_pulse: false
})

// === Kick Subcount Styling ===
export const subcountStyle = reactive({
  kick_subcount: 0,
  kick_subgoal: null,
  kick_subcount_size: 32,
  kick_subcount_color: '#ffffff',
  kick_subcount_bg: '#000000',
  kick_subcount_border: true,
  kick_subcount_transparent: false
})

// === Leaderboard Styling ===
export const leaderboardStyle = reactive({
  max_entries: 10,
  text_color: '#ffffff',
  bg_color: '#000000',
  transparent_bg: false,
  show_border: true,
  border_color: '#ffffff',
  border_style: 'solid'
})


// === Submit Styling ===
export const submitStyle = async () => {
  const payload = {
    ...style,
    font_size: typeof style.font_size === 'number'
      ? `${style.font_size}px`
      : style.font_size
  }

  await fetch('http://127.0.0.1:5000/set_styling', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  })
}

export const saveLeaderboardStyle = async () => {
  await fetch('http://127.0.0.1:5000/set_leaderboard_style', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ leaderboard_style: leaderboardStyle })
  })
}