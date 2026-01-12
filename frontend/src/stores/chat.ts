import { defineStore } from 'pinia'
import { ref } from 'vue'

export interface Message {
  type: 'public' | 'private' | 'system'
  username?: string
  from?: string
  to?: string
  message: string
  timestamp: string
}

export const useChatStore = defineStore('chat', () => {
  const username = ref<string>('')
  const users = ref<string[]>([])
  const messages = ref<Message[]>([])
  const privateMessages = ref<Map<string, Message[]>>(new Map())
  const ws = ref<WebSocket | null>(null)

  const connect = (user: string) => {
    username.value = user
    const wsUrl = import.meta.env.VITE_WS_URL || 'ws://localhost:8000/ws'
    ws.value = new WebSocket(`${wsUrl}/${user}`)

    ws.value.onmessage = (event) => {
      const data = JSON.parse(event.data)

      if (data.type === 'user_list') {
        users.value = data.users
      } else if (data.type === 'private') {
        const otherUser = data.from === username.value ? data.to : data.from
        if (!privateMessages.value.has(otherUser)) {
          privateMessages.value.set(otherUser, [])
        }
        privateMessages.value.get(otherUser)?.push(data)
      } else {
        messages.value.push(data)
      }
    }
  }

  const sendPublicMessage = (message: string) => {
    if (ws.value && ws.value.readyState === WebSocket.OPEN) {
      ws.value.send(JSON.stringify({
        type: 'public',
        message
      }))
    }
  }

  const sendPrivateMessage = (to: string, message: string) => {
    if (ws.value && ws.value.readyState === WebSocket.OPEN) {
      ws.value.send(JSON.stringify({
        type: 'private',
        to,
        message
      }))
    }
  }

  const disconnect = () => {
    if (ws.value) {
      ws.value.close()
      ws.value = null
    }
  }

  return {
    username,
    users,
    messages,
    privateMessages,
    connect,
    sendPublicMessage,
    sendPrivateMessage,
    disconnect
  }
})
