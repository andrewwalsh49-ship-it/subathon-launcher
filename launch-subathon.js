const { exec, spawn } = require('child_process')
const http = require('http')
const clipboardy = require('clipboardy')
const path = require('path')

// Load channel name from config
const config = require('./config.json')
const channelName = config.channel || 'default_channel'

// Step 1: Start Redis silently
spawn(path.join(__dirname, 'backend', 'redis', 'redis-server.exe'), [
  path.join(__dirname, 'backend', 'redis', 'redis.conf')
], {
  detached: true,
  stdio: 'ignore',
  windowsHide: true
}).unref()

// Step 2: Start frontend (Vite dev server)
exec('npm run dev', {
  cwd: __dirname,
  windowsHide: true
}, (err) => {
  if (err) {
    console.error('Failed to start frontend:', err)
    return
  }
})

// Step 3: Start backend server
exec('node server.js', {
  cwd: path.join(__dirname, 'backend'),
  windowsHide: true
}, (err) => {
  if (err) {
    console.error('Failed to start backend:', err)
    return
  }
})

// Step 4: Start ngrok silently
spawn(path.join(__dirname, 'ngrok.exe'), ['http', '5173'], {
  detached: true,
  stdio: 'ignore',
  windowsHide: true
}).unref()

// Step 5: Wait for ngrok to initialize and fetch public URL
setTimeout(() => {
  http.get('http://127.0.0.1:4040/api/tunnels', (res) => {
    let data = ''
    res.on('data', chunk => data += chunk)
    res.on('end', () => {
      try {
        const tunnels = JSON.parse(data).tunnels
        const publicUrl = tunnels[0]?.public_url
        if (publicUrl) {
          const overlayUrl = `${publicUrl}/overlay?channel=${channelName}`
          clipboardy.writeSync(overlayUrl)
          exec(`start ${overlayUrl}`)
          console.log(`Overlay is live at: ${overlayUrl}`)
        } else {
          console.error('ngrok tunnel not found.')
        }
      } catch (err) {
        console.error('Failed to parse ngrok response:', err)
      }
    })
  }).on('error', err => {
    console.error('Failed to fetch ngrok URL:', err)
  })
}, 5000)

const fs = require('fs')
const envPath = path.join(__dirname, 'frontend', '.env')

const overlayUrl = `${publicUrl}/overlay?channel=${channelName}`

// Write to .env file
fs.writeFileSync(envPath, `VITE_PUBLIC_URL=${publicUrl}\n`)
console.log(`✅ Injected ngrok URL into .env: ${publicUrl}`)