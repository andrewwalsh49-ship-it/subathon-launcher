const express = require('express')
const redis = require('redis')
const app = express()
const port = 3000

// Connect to Redis
const client = redis.createClient()
client.connect().catch(console.error)

// Example route
app.get('/api/overlay/:channel', async (req, res) => {
  const channel = req.params.channel
  const data = await client.get(`overlay:${channel}`)
  res.json({ channel, data })
})

app.listen(port, () => {
  console.log(`Backend running on http://localhost:${port}`)
})