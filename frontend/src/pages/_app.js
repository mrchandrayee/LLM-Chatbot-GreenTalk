import '../styles/globals.css'
import { useEffect } from 'react'
import { useAuthStore } from '../store/authStore'
import { useChatStore } from '../store/chatStore'
import ErrorBoundary from '../components/ErrorBoundary'

export default function App({ Component, pageProps }) {
  const { checkAuthStatus } = useAuthStore()
  const { loadSessions } = useChatStore()

  useEffect(() => {
    // Check authentication status on app start
    checkAuthStatus()
    
    // Load chat sessions from localStorage or API
    loadSessions()
  }, [checkAuthStatus, loadSessions])

  return (
    <ErrorBoundary>
      <Component {...pageProps} />
    </ErrorBoundary>
  )
}
