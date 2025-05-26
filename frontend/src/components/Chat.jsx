import { useState, useRef, useEffect } from 'react'
import { useChatStore } from '../store/chatStore'
import MessageList from './MessageList'
import MessageInput from './MessageInput'
import WelcomeMessage from './WelcomeMessage'

const Chat = () => {
  const { currentSession, isTyping } = useChatStore()
  const [inputValue, setInputValue] = useState('')
  const messagesEndRef = useRef(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  useEffect(() => {
    scrollToBottom()
  }, [currentSession?.messages, isTyping])

  return (
    <div className="flex h-[calc(100vh-4rem)] flex-col">
      <div className="flex-1 overflow-y-auto">
        {!currentSession || currentSession.messages.length === 0 ? (
          <WelcomeMessage />
        ) : (
          <div className="mx-auto max-w-3xl px-4 py-6">
            <MessageList messages={currentSession.messages} />
            {isTyping && (
              <div className="flex justify-start mb-4">
                <div className="flex items-center space-x-2 bg-gray-100 rounded-lg px-4 py-2">
                  <div className="flex space-x-1">
                    <div className="h-2 w-2 bg-gray-400 rounded-full animate-bounce"></div>
                    <div className="h-2 w-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.1s' }}></div>
                    <div className="h-2 w-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
                  </div>
                  <span className="text-sm text-gray-500">Assistant is typing...</span>
                </div>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>
        )}
      </div>

      <div className="border-t border-gray-200 bg-white">
        <div className="mx-auto max-w-3xl px-4 py-4">
          <MessageInput 
            value={inputValue}
            onChange={setInputValue}
            disabled={isTyping}
          />
        </div>
      </div>
    </div>
  )
}

export default Chat
