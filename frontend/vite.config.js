import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import path from 'path'

export default defineConfig({
  plugins: [vue()],
  build: {
    outDir: 'dist'
  },
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './'),
      '@components': path.resolve(__dirname, './components'),
      '@composables': path.resolve(__dirname, './composables'),
      '@styles': path.resolve(__dirname, './styles'),
      '@views': path.resolve(__dirname, './views')
    }
  }
})