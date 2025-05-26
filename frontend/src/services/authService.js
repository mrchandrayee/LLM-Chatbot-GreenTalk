import api from './api'

export const authService = {
  // Login user
  async login(credentials) {
    try {
      const response = await api.post('/auth/login', credentials)
      const { access_token, user } = response.data
      
      // Store token and user data
      if (typeof window !== 'undefined') {
        localStorage.setItem('token', access_token)
        localStorage.setItem('user', JSON.stringify(user))
      }
      
      return { success: true, data: { user, token: access_token } }
    } catch (error) {
      return { 
        success: false, 
        error: error.response?.data?.detail || 'Login failed' 
      }
    }
  },

  // Register user
  async register(userData) {
    try {
      const response = await api.post('/auth/register', userData)
      const { access_token, user } = response.data
      
      // Store token and user data
      if (typeof window !== 'undefined') {
        localStorage.setItem('token', access_token)
        localStorage.setItem('user', JSON.stringify(user))
      }
      
      return { success: true, data: { user, token: access_token } }
    } catch (error) {
      return { 
        success: false, 
        error: error.response?.data?.detail || 'Registration failed' 
      }
    }
  },

  // Logout user
  async logout() {
    try {
      await api.post('/auth/logout')
    } catch (error) {
      console.error('Logout error:', error)
    } finally {
      // Clear local storage regardless of API call success
      if (typeof window !== 'undefined') {
        localStorage.removeItem('token')
        localStorage.removeItem('user')
      }
    }
  },

  // Get current user
  async getCurrentUser() {
    try {
      const response = await api.get('/auth/me')
      return { success: true, data: response.data }
    } catch (error) {
      return { 
        success: false, 
        error: error.response?.data?.detail || 'Failed to get user' 
      }
    }
  },

  // Update user profile
  async updateProfile(userData) {
    try {
      const response = await api.put('/auth/profile', userData)
      const updatedUser = response.data
      
      // Update local storage
      if (typeof window !== 'undefined') {
        localStorage.setItem('user', JSON.stringify(updatedUser))
      }
      
      return { success: true, data: updatedUser }
    } catch (error) {
      return { 
        success: false, 
        error: error.response?.data?.detail || 'Profile update failed' 
      }
    }
  },

  // Check if user is authenticated
  isAuthenticated() {
    if (typeof window === 'undefined') return false
    const token = localStorage.getItem('token')
    const user = localStorage.getItem('user')
    return !!(token && user)
  },

  // Get stored user data
  getStoredUser() {
    if (typeof window === 'undefined') return null
    const userStr = localStorage.getItem('user')
    try {
      return userStr ? JSON.parse(userStr) : null
    } catch {
      return null
    }
  },

  // Demo login (for development/testing)
  async demoLogin(userType = 'citizen') {
    const demoCredentials = {
      citizen: { email: 'citizen@demo.com', password: 'demo123' },
      business: { email: 'business@demo.com', password: 'demo123' },
      government: { email: 'gov@demo.com', password: 'demo123' },
    }

    return this.login(demoCredentials[userType] || demoCredentials.citizen)
  }
}
