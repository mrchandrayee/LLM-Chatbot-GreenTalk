import { useState, useEffect } from 'react'
import { useAuthStore } from '../store/authStore'
import { useRouter } from 'next/router'

export const useAuth = () => {
  const router = useRouter()
  const {
    user,
    isAuthenticated,
    isLoading,
    error,
    login,
    register,
    logout,
    updateProfile,
    checkAuthStatus,
    demoLogin,
    clearError,
  } = useAuthStore()

  const [formErrors, setFormErrors] = useState({})

  useEffect(() => {
    checkAuthStatus()
  }, [checkAuthStatus])

  const handleLogin = async (credentials) => {
    setFormErrors({})
    clearError()
    
    const result = await login(credentials.email, credentials.password)
    
    if (result.success) {
      router.push('/chat')
      return { success: true }
    } else {
      setFormErrors({ general: result.error })
      return { success: false, error: result.error }
    }
  }

  const handleRegister = async (userData) => {
    setFormErrors({})
    clearError()
    
    const result = await register(userData)
    
    if (result.success) {
      router.push('/chat')
      return { success: true }
    } else {
      setFormErrors({ general: result.error })
      return { success: false, error: result.error }
    }
  }

  const handleLogout = async () => {
    await logout()
    router.push('/')
  }

  const handleDemoLogin = async (userType = 'citizen') => {
    setFormErrors({})
    clearError()
    
    const result = await demoLogin(userType)
    
    if (result.success) {
      router.push('/chat')
      return { success: true }
    } else {
      setFormErrors({ general: result.error })
      return { success: false, error: result.error }
    }
  }

  const handleUpdateProfile = async (profileData) => {
    setFormErrors({})
    clearError()
    
    const result = await updateProfile(profileData)
    
    if (result.success) {
      return { success: true }
    } else {
      setFormErrors({ general: result.error })
      return { success: false, error: result.error }
    }
  }

  const clearFormErrors = () => {
    setFormErrors({})
    clearError()
  }

  const requireAuth = (callback) => {
    if (!isAuthenticated) {
      router.push('/auth')
      return false
    }
    if (callback) callback()
    return true
  }

  return {
    // State
    user,
    isAuthenticated,
    isLoading,
    error,
    formErrors,
    
    // Actions
    handleLogin,
    handleRegister,
    handleLogout,
    handleDemoLogin,
    handleUpdateProfile,
    clearFormErrors,
    requireAuth,
    
    // Utils
    getUserDisplayName: () => user?.name || user?.email || 'User',
    getUserInitials: () => {
      if (!user?.name) return '??'
      return user.name
        .split(' ')
        .map(word => word.charAt(0))
        .join('')
        .toUpperCase()
        .slice(0, 2)
    },
    isUserType: (type) => user?.userType === type,
  }
}
