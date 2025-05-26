import api from './api'

export const chatService = {
  // Send message and get response
  async sendMessage(message, sessionId = null, language = 'en') {
    try {
      const response = await api.post('/chat/message', {
        message,
        session_id: sessionId,
        language,
      })
      
      return { success: true, data: response.data }
    } catch (error) {
      return { 
        success: false, 
        error: error.response?.data?.detail || 'Failed to send message' 
      }
    }
  },

  // Create new chat session
  async createSession(language = 'en') {
    try {
      const response = await api.post('/chat/sessions', { language })
      return { success: true, data: response.data }
    } catch (error) {
      return { 
        success: false, 
        error: error.response?.data?.detail || 'Failed to create session' 
      }
    }
  },

  // Get chat sessions
  async getSessions(limit = 20, offset = 0) {
    try {
      const response = await api.get(`/chat/sessions?limit=${limit}&offset=${offset}`)
      return { success: true, data: response.data }
    } catch (error) {
      return { 
        success: false, 
        error: error.response?.data?.detail || 'Failed to get sessions' 
      }
    }
  },

  // Get session messages
  async getSessionMessages(sessionId) {
    try {
      const response = await api.get(`/chat/sessions/${sessionId}/messages`)
      return { success: true, data: response.data }
    } catch (error) {
      return { 
        success: false, 
        error: error.response?.data?.detail || 'Failed to get messages' 
      }
    }
  },

  // Update session title
  async updateSessionTitle(sessionId, title) {
    try {
      const response = await api.put(`/chat/sessions/${sessionId}`, { title })
      return { success: true, data: response.data }
    } catch (error) {
      return { 
        success: false, 
        error: error.response?.data?.detail || 'Failed to update session' 
      }
    }
  },

  // Delete session
  async deleteSession(sessionId) {
    try {
      await api.delete(`/chat/sessions/${sessionId}`)
      return { success: true }
    } catch (error) {
      return { 
        success: false, 
        error: error.response?.data?.detail || 'Failed to delete session' 
      }
    }
  },

  // Get suggested questions
  async getSuggestedQuestions(language = 'en') {
    try {
      const response = await api.get(`/chat/suggestions?language=${language}`)
      return { success: true, data: response.data }
    } catch (error) {
      return { 
        success: false, 
        error: error.response?.data?.detail || 'Failed to get suggestions' 
      }
    }
  },

  // Search documents
  async searchDocuments(query, language = 'en') {
    try {
      const response = await api.get(`/documents/search?q=${encodeURIComponent(query)}&language=${language}`)
      return { success: true, data: response.data }
    } catch (error) {
      return { 
        success: false, 
        error: error.response?.data?.detail || 'Failed to search documents' 
      }
    }
  },

  // Get document by ID
  async getDocument(documentId) {
    try {
      const response = await api.get(`/documents/${documentId}`)
      return { success: true, data: response.data }
    } catch (error) {
      return { 
        success: false, 
        error: error.response?.data?.detail || 'Failed to get document' 
      }
    }
  },

  // Translate text
  async translateText(text, targetLanguage, sourceLanguage = 'en') {
    try {
      const response = await api.post('/translate', {
        text,
        target_language: targetLanguage,
        source_language: sourceLanguage,
      })
      return { success: true, data: response.data }
    } catch (error) {
      return { 
        success: false, 
        error: error.response?.data?.detail || 'Translation failed' 
      }
    }
  },

  // Get chat analytics
  async getChatAnalytics() {
    try {
      const response = await api.get('/chat/analytics')
      return { success: true, data: response.data }
    } catch (error) {
      return { 
        success: false, 
        error: error.response?.data?.detail || 'Failed to get analytics' 
      }
    }
  }
}
