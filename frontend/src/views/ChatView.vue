<template>
  <div class="chat-container">
    <div class="sidebar">
      <div class="user-info">
        <h3>{{ chatStore.username }}</h3>
        <button @click="handleLogout" class="logout-btn">Déconnexion</button>
      </div>
      <div class="users-list">
        <h4>Utilisateurs connectés ({{ chatStore.users.length }})</h4>
        <ul>
          <li
            v-for="user in chatStore.users"
            :key="user"
            @click="selectUser(user)"
            :class="{ active: selectedUser === user }"
          >
            {{ user }}
          </li>
        </ul>
      </div>
    </div>

    <div class="main-chat">
      <div class="chat-header">
        <h2>{{ selectedUser ? `Chat avec ${selectedUser}` : 'Chat Public' }}</h2>
      </div>

      <div class="messages" ref="messagesContainer">
        <div
          v-for="(msg, index) in displayedMessages"
          :key="index"
          :class="['message', msg.type, { own: msg.username === chatStore.username || msg.from === chatStore.username }]"
        >
          <div v-if="msg.type === 'system'" class="system-message">
            {{ msg.message }}
          </div>
          <div v-else class="message-content">
            <span class="message-author">{{ msg.username || msg.from }}</span>
            <span class="message-text">{{ msg.message }}</span>
            <span class="message-time">{{ formatTime(msg.timestamp) }}</span>
          </div>
        </div>
      </div>

      <div class="message-input">
        <input
          v-model="newMessage"
          @keyup.enter="sendMessage"
          type="text"
          placeholder="Tapez votre message..."
        />
        <button @click="sendMessage" :disabled="!newMessage.trim()">
          Envoyer
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onUnmounted, nextTick, watch } from 'vue'
import { useRouter } from 'vue-router'
import { useChatStore } from '../stores/chat'

const router = useRouter()
const chatStore = useChatStore()
const newMessage = ref('')
const selectedUser = ref<string | null>(null)
const messagesContainer = ref<HTMLElement | null>(null)

const displayedMessages = computed(() => {
  if (selectedUser.value) {
    return chatStore.privateMessages.get(selectedUser.value) || []
  }
  return chatStore.messages
})

const selectUser = (user: string) => {
  if (user !== chatStore.username) {
    selectedUser.value = user
  }
}

const sendMessage = () => {
  if (newMessage.value.trim()) {
    if (selectedUser.value) {
      chatStore.sendPrivateMessage(selectedUser.value, newMessage.value)
    } else {
      chatStore.sendPublicMessage(newMessage.value)
    }
    newMessage.value = ''
    scrollToBottom()
  }
}

const handleLogout = () => {
  chatStore.disconnect()
  router.push('/')
}

const formatTime = (timestamp: string) => {
  const date = new Date(timestamp)
  return date.toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' })
}

const scrollToBottom = async () => {
  await nextTick()
  if (messagesContainer.value) {
    messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
  }
}

watch(displayedMessages, () => {
  scrollToBottom()
})

onUnmounted(() => {
  chatStore.disconnect()
})
</script>

<style scoped>
.chat-container {
  display: flex;
  height: 100vh;
  background: #f5f5f5;
}

.sidebar {
  width: 250px;
  background: white;
  border-right: 1px solid #e0e0e0;
  display: flex;
  flex-direction: column;
}

.user-info {
  padding: 1rem;
  border-bottom: 1px solid #e0e0e0;
}

.user-info h3 {
  margin: 0 0 0.5rem 0;
  color: #333;
}

.logout-btn {
  width: 100%;
  padding: 0.5rem;
  background: #f44336;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.users-list {
  flex: 1;
  overflow-y: auto;
  padding: 1rem;
}

.users-list h4 {
  margin: 0 0 1rem 0;
  color: #666;
  font-size: 0.9rem;
}

.users-list ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

.users-list li {
  padding: 0.75rem;
  margin-bottom: 0.5rem;
  border-radius: 4px;
  cursor: pointer;
  transition: background 0.2s;
}

.users-list li:hover {
  background: #f0f0f0;
}

.users-list li.active {
  background: #667eea;
  color: white;
}

.main-chat {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.chat-header {
  background: white;
  padding: 1rem;
  border-bottom: 1px solid #e0e0e0;
}

.chat-header h2 {
  margin: 0;
  color: #333;
}

.messages {
  flex: 1;
  overflow-y: auto;
  padding: 1rem;
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.message {
  display: flex;
  flex-direction: column;
}

.message.own {
  align-items: flex-end;
}

.system-message {
  text-align: center;
  color: #999;
  font-size: 0.9rem;
  font-style: italic;
}

.message-content {
  max-width: 70%;
  background: white;
  padding: 0.75rem;
  border-radius: 8px;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
}

.message.own .message-content {
  background: #667eea;
  color: white;
}

.message-author {
  display: block;
  font-weight: 600;
  margin-bottom: 0.25rem;
  font-size: 0.85rem;
}

.message.own .message-author {
  color: #e0e7ff;
}

.message-text {
  display: block;
  margin-bottom: 0.25rem;
}

.message-time {
  display: block;
  font-size: 0.75rem;
  color: #999;
}

.message.own .message-time {
  color: #d0d7ff;
}

.message-input {
  background: white;
  padding: 1rem;
  border-top: 1px solid #e0e0e0;
  display: flex;
  gap: 1rem;
}

.message-input input {
  flex: 1;
  padding: 0.75rem;
  border: 2px solid #e0e0e0;
  border-radius: 4px;
  font-size: 1rem;
}

.message-input input:focus {
  outline: none;
  border-color: #667eea;
}

.message-input button {
  padding: 0.75rem 1.5rem;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-weight: 500;
}

.message-input button:hover:not(:disabled) {
  background: #5568d3;
}

.message-input button:disabled {
  background: #ccc;
  cursor: not-allowed;
}
</style>
