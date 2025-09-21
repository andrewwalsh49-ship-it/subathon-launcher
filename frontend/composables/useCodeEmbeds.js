import { ref } from 'vue'

export function useCodeEmbeds() {
  const embedUrl = ref('https://yourdomain.com/overlay?channel=yourchannelname')

  function copyEmbed() {
    navigator.clipboard.writeText(embedUrl.value)
  }

  return { embedUrl, copyEmbed }
}