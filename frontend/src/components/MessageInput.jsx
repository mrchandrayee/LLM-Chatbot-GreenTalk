import { useState, useRef } from 'react'
import { useChatStore } from '../store/chatStore'

const MessageInput = ({ value, onChange, disabled }) => {
  const { sendMessage } = useChatStore()
  const textareaRef = useRef(null)

  const handleSubmit = (e) => {
    e.preventDefault()
    if (value.trim() && !disabled) {
      sendMessage(value.trim())
      onChange('')
      // Reset textarea height
      if (textareaRef.current) {
        textareaRef.current.style.height = 'auto'
      }
    }
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSubmit(e)
    }
  }

  const handleTextareaChange = (e) => {
    onChange(e.target.value)
    
    // Auto-resize textarea
    const textarea = e.target
    textarea.style.height = 'auto'
    textarea.style.height = Math.min(textarea.scrollHeight, 120) + 'px'
  }

  return (
    <form onSubmit={handleSubmit} className="relative">
      <div className="relative flex items-end space-x-3">
        <div className="flex-1 relative">
          <textarea
            ref={textareaRef}
            value={value}
            onChange={handleTextareaChange}
            onKeyPress={handleKeyPress}
            disabled={disabled}
            placeholder="Ask about environmental guidelines, laws, compliance requirements..."
            className="w-full resize-none rounded-lg border border-gray-300 bg-white px-4 py-3 pr-12 text-sm placeholder-gray-500 focus:border-blue-500 focus:outline-none focus:ring-1 focus:ring-blue-500 disabled:bg-gray-50 disabled:cursor-not-allowed"
            rows={1}
            style={{ minHeight: '48px', maxHeight: '120px' }}
          />
          
          {/* Send Button */}
          <button
            type="submit"
            disabled={!value.trim() || disabled}
            className="absolute bottom-2 right-2 rounded-md bg-blue-600 p-2 text-white hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 disabled:bg-gray-300 disabled:cursor-not-allowed"
          >
            <svg className="h-4 w-4" fill="none" viewBox="0 0 24 24" strokeWidth="1.5" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" d="M6 12L3.269 3.126A59.768 59.768 0 0121.485 12 59.77 59.77 0 013.27 20.876L5.999 12zm0 0h7.5" />
            </svg>
          </button>
        </div>
      </div>
      
      {/* Quick Actions */}
      <div className="mt-2 flex flex-wrap gap-2">
        <QuickActionButton 
          onClick={() => onChange("What are the key environmental laws in India?")}
          disabled={disabled}
        >
          Environmental Laws
        </QuickActionButton>
        <QuickActionButton 
          onClick={() => onChange("How to get environmental clearance?")}
          disabled={disabled}
        >
          Clearance Process
        </QuickActionButton>
        <QuickActionButton 
          onClick={() => onChange("Waste management guidelines")}
          disabled={disabled}
        >
          Waste Management
        </QuickActionButton>
        <QuickActionButton 
          onClick={() => onChange("Pollution control standards")}
          disabled={disabled}
        >
          Pollution Control
        </QuickActionButton>
      </div>
    </form>
  )
}

const QuickActionButton = ({ children, onClick, disabled }) => {
  return (
    <button
      type="button"
      onClick={onClick}
      disabled={disabled}
      className="inline-flex items-center rounded-full bg-gray-100 px-3 py-1 text-xs font-medium text-gray-700 hover:bg-gray-200 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 disabled:opacity-50 disabled:cursor-not-allowed"
    >
      {children}
    </button>
  )
}

export default MessageInput
