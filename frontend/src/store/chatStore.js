
import { create } from 'zustand'
import { chatService } from '../services/chatService'

export const useChatStore = create((set, get) => ({
  currentSession: null,
  sessions: [],
  isLoading: false,
  isTyping: false,
  selectedLanguage: 'en',

  createSession: () => {
    const newSession = {
      id: Math.random().toString(36).substr(2, 9),
      title: 'New Chat',
      language: get().selectedLanguage,
      messages: [],
      created_at: new Date().toISOString(),
      updated_at: new Date().toISOString(),
    }
    
    set((state) => ({
      currentSession: newSession,
      sessions: [newSession, ...state.sessions],
    }))
  },

  setCurrentSession: (session) => {
    set({ currentSession: session })
  },

  addMessage: (message) => {
    const newMessage = {
      ...message,
      id: Math.random().toString(36).substr(2, 9),
      timestamp: new Date().toISOString(),
    }

    set((state) => {
      if (!state.currentSession) {
        // Create new session if none exists
        const newSession = {
          id: Math.random().toString(36).substr(2, 9),
          title: message.content.slice(0, 50) + (message.content.length > 50 ? '...' : ''),
          language: state.selectedLanguage,
          messages: [newMessage],
          created_at: new Date().toISOString(),
          updated_at: new Date().toISOString(),
        }
        
        return {
          currentSession: newSession,
          sessions: [newSession, ...state.sessions],
        }
      }

      const updatedSession = {
        ...state.currentSession,
        messages: [...state.currentSession.messages, newMessage],
        updated_at: new Date().toISOString(),
      }

      return {
        currentSession: updatedSession,
        sessions: state.sessions.map(s => 
          s.id === updatedSession.id ? updatedSession : s
        ),
      }
    })
  },

  updateLastMessage: (content, sources) => {
    set((state) => {
      if (!state.currentSession || state.currentSession.messages.length === 0) {
        return state
      }

      const messages = [...state.currentSession.messages]
      const lastMessage = messages[messages.length - 1]
      
      if (lastMessage.role === 'assistant') {
        messages[messages.length - 1] = {
          ...lastMessage,
          content,
          sources,
          isLoading: false,
        }
      }

      const updatedSession = {
        ...state.currentSession,
        messages,
        updated_at: new Date().toISOString(),
      }

      return {
        currentSession: updatedSession,
        sessions: state.sessions.map(s => 
          s.id === updatedSession.id ? updatedSession : s
        ),
      }
    })
  },

  setIsTyping: (typing) => {
    set({ isTyping: typing })
  },

  setLanguage: (language) => {
    set({ selectedLanguage: language })
  },
  loadSessions: async () => {
    set({ isLoading: true })
    try {
      const result = await chatService.getSessions()
      if (result.success) {
        set({ 
          sessions: result.data,
          isLoading: false 
        })
      } else {
        console.error('Failed to load sessions:', result.error)
        set({ isLoading: false })
      }
    } catch (error) {
      console.error('Failed to load sessions:', error)
      set({ isLoading: false })
    }
  },
  sendMessage: async (content) => {
    const { addMessage, setIsTyping, selectedLanguage, currentSession, updateLastMessage } = get()
    
    // Add user message
    addMessage({
      content,
      role: 'user',
      language: selectedLanguage,
    })

    // Add loading assistant message
    addMessage({
      content: '',
      role: 'assistant',
      language: selectedLanguage,
      isLoading: true,
    })

    setIsTyping(true)

    try {
      const result = await chatService.sendMessage(
        content,
        currentSession?.id,
        selectedLanguage
      )

      if (result.success) {
        const { response, sources, session_id } = result.data
        
        // Update session ID if this was a new session
        if (session_id && (!currentSession || currentSession.id !== session_id)) {
          set((state) => ({
            currentSession: {
              ...state.currentSession,
              id: session_id,
            }
          }))
        }
        
        updateLastMessage(response, sources)
      } else {
        updateLastMessage('Sorry, I encountered an error. Please try again.')
      }
    } catch (error) {
      console.error('Chat error:', error)
      updateLastMessage('Sorry, I encountered an error. Please try again.')
    } finally {
      setIsTyping(false)
    }
  },
}))
