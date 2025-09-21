import { createApp } from 'vue'
import App from './App.vue'

createApp(App).mount('#app')

const baseUrl = import.meta.env.VITE_PUBLIC_URL
const channel = new URLSearchParams(window.location.search).get('channel')

fetch(`${baseUrl}/api/overlay/${channel}`)
  .then(res => res.json())
  .then(data => {
    console.log('Overlay data:', data)
    // Update overlay visuals here
  })