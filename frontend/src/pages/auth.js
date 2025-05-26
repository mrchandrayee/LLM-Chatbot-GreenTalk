import { useEffect, useState } from 'react'
import { useRouter } from 'next/router'
import { useAuthStore } from '../store/authStore'
import Layout from '../components/Layout'
import Login from '../components/Login'
import Register from '../components/Register'

export default function AuthPage() {
  const router = useRouter()
  const { isAuthenticated } = useAuthStore()
  const [isLoginMode, setIsLoginMode] = useState(true)

  useEffect(() => {
    // Redirect authenticated users to chat
    if (isAuthenticated) {
      router.push('/chat')
    }
  }, [isAuthenticated, router])

  useEffect(() => {
    // Check URL query for auth mode
    const { mode } = router.query
    if (mode === 'register') {
      setIsLoginMode(false)
    } else if (mode === 'login') {
      setIsLoginMode(true)
    }
  }, [router.query])

  const toggleMode = () => {
    setIsLoginMode(!isLoginMode)
    router.push(
      `/auth?mode=${!isLoginMode ? 'login' : 'register'}`,
      undefined,
      { shallow: true }
    )
  }

  if (isAuthenticated) {
    return (
      <Layout>
        <div className="min-h-screen flex items-center justify-center">
          <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-green-500"></div>
        </div>
      </Layout>
    )
  }

  return (
    <Layout>
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-green-50 to-blue-50 py-12 px-4 sm:px-6 lg:px-8">
        <div className="max-w-md w-full space-y-8">
          <div className="text-center">
            <h1 className="text-4xl font-bold text-gray-900 mb-2">
              GreenTalk AI
            </h1>
            <p className="text-lg text-gray-600 mb-8">
              Your AI Assistant for Environmental Guidelines in India
            </p>
          </div>

          {isLoginMode ? <Login /> : <Register />}

          <div className="text-center">
            <button
              onClick={toggleMode}
              className="text-green-600 hover:text-green-500 font-medium"
            >
              {isLoginMode 
                ? "Don't have an account? Sign up" 
                : "Already have an account? Sign in"
              }
            </button>
          </div>
        </div>
      </div>
    </Layout>
  )
}
