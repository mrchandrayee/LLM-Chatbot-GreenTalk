import { useEffect } from 'react'
import { useRouter } from 'next/router'
import { useAuthStore } from '../store/authStore'
import Layout from '../components/Layout'
import Login from '../components/Login'

export default function Home() {
  const router = useRouter()
  const { isAuthenticated, user, logout } = useAuthStore()

  useEffect(() => {
    // Redirect authenticated users to chat page
    if (isAuthenticated && user) {
      router.push('/chat')
    }
  }, [isAuthenticated, user, router])

  // Show login page for unauthenticated users
  if (!isAuthenticated) {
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
            <Login />
          </div>
        </div>
      </Layout>
    )
  }

  // Show loading while redirecting
  return (
    <Layout>
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-green-500"></div>
      </div>
    </Layout>
  )
}
