import { useEffect } from 'react'
import { useRouter } from 'next/router'
import { useAuthStore } from '../store/authStore'
import { useChatStore } from '../store/chatStore'
import Layout from '../components/Layout'
import Chat from '../components/Chat'
import WelcomeMessage from '../components/WelcomeMessage'

export default function ChatPage() {
  const router = useRouter()
  const { isAuthenticated, user } = useAuthStore()
  const { currentSession, createSession } = useChatStore()

  useEffect(() => {
    // Redirect unauthenticated users to home
    if (!isAuthenticated) {
      router.push('/')
      return
    }

    // Create initial session if none exists
    if (!currentSession) {
      createSession()
    }
  }, [isAuthenticated, currentSession, router, createSession])

  // Show loading for unauthenticated users
  if (!isAuthenticated) {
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
      <div className="flex flex-col h-screen bg-gray-50">
        {currentSession && currentSession.messages.length === 0 ? (
          <WelcomeMessage />
        ) : (
          <Chat />
        )}
      </div>
    </Layout>
  )
}
