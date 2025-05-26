import { useState } from 'react'
import { useAuthStore } from '../store/authStore'
import Sidebar from './Sidebar'
import Header from './Header'

const Layout = ({ children }) => {
  const [sidebarOpen, setSidebarOpen] = useState(false)
  const { isAuthenticated } = useAuthStore()

  return (
    <div className="min-h-screen bg-gray-50">
      {isAuthenticated && (
        <Sidebar 
          sidebarOpen={sidebarOpen} 
          setSidebarOpen={setSidebarOpen} 
        />
      )}
      
      <div className={`flex flex-col ${isAuthenticated ? 'lg:pl-64' : ''}`}>
        <Header 
          setSidebarOpen={setSidebarOpen}
          showMenuButton={isAuthenticated}
        />
        
        <main className="flex-1">
          {children}
        </main>
      </div>
    </div>
  )
}

export default Layout
