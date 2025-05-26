import { useEffect, useRef } from 'react'
import { useChatStore } from '../store/chatStore'
import { useAuthStore } from '../store/authStore'

export const useChat = () => {
  const {
    currentSession,
    sessions,
    isLoading,
    isTyping,
    selectedLanguage,
    createSession,
    setCurrentSession,
    sendMessage,
    setLanguage,
    loadSessions,
  } = useChatStore()

  const { isAuthenticated, user } = useAuthStore()
  const messagesEndRef = useRef(null)

  // Auto-scroll to bottom when new messages arrive
  useEffect(() => {
    scrollToBottom()
  }, [currentSession?.messages])

  // Load sessions when user is authenticated
  useEffect(() => {
    if (isAuthenticated && user) {
      loadSessions()
    }
  }, [isAuthenticated, user, loadSessions])

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  const handleSendMessage = async (message) => {
    if (!message.trim()) return false
    
    try {
      await sendMessage(message)
      return true
    } catch (error) {
      console.error('Failed to send message:', error)
      return false
    }
  }

  const handleNewChat = () => {
    createSession()
  }

  const handleLanguageChange = (language) => {
    setLanguage(language)
  }

  const getCurrentMessages = () => {
    return currentSession?.messages || []
  }

  const hasMessages = () => {
    return getCurrentMessages().length > 0
  }

  return {
    // State
    currentSession,
    sessions,
    isLoading,
    isTyping,
    selectedLanguage,
    messages: getCurrentMessages(),
    hasMessages: hasMessages(),
    
    // Actions
    handleSendMessage,
    handleNewChat,
    handleLanguageChange,
    setCurrentSession,
    scrollToBottom,
    
    // Refs
    messagesEndRef,
    
    // Computed
    canSendMessage: isAuthenticated && !isTyping,
  }
}
