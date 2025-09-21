// frontend/composables/useDashboardTabs.js
import { ref } from 'vue'
import SubathonRules from '@components/SubathonRules.vue'
import DesignTimer from '@components/DesignTimer.vue'
import GraphicsPanel from '@components/GraphicsPanel.vue'
import CodeEmbeds from '@components/CodeEmbeds.vue'
import LaunchSubathon from '@components/LaunchSubathon.vue'
import ManualControls from '@components/ManualControls.vue'

export const tabs = [
  'Subathon Rules',
  'Design Timer',
  'Graphics',
  'Code Embeds',
  'Launch Subathon',
  'Manual Controls'
]

export const activeTab = ref('Subathon Rules')

export const tabComponents = {
  'Subathon Rules': SubathonRules,
  'Design Timer': DesignTimer,
  'Graphics': GraphicsPanel,
  'Code Embeds': CodeEmbeds,
  'Launch Subathon': LaunchSubathon,
  'Manual Controls': ManualControls
}