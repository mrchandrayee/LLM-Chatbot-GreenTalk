import { classNames } from '../utils/helpers'

const LoadingSpinner = ({ size = 'md', color = 'green', className = '' }) => {
  const sizeClasses = {
    sm: 'h-4 w-4',
    md: 'h-8 w-8',
    lg: 'h-12 w-12',
    xl: 'h-16 w-16',
  }

  const colorClasses = {
    green: 'border-green-500',
    blue: 'border-blue-500',
    gray: 'border-gray-500',
    white: 'border-white',
  }

  return (
    <div
      className={classNames(
        'animate-spin rounded-full border-2 border-t-transparent',
        sizeClasses[size],
        colorClasses[color],
        className
      )}
    />
  )
}

const LoadingScreen = ({ message = 'Loading...' }) => {
  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-green-50 to-blue-50">
      <div className="text-center">
        <LoadingSpinner size="xl" />
        <p className="mt-4 text-lg text-gray-600">{message}</p>
      </div>
    </div>
  )
}

const LoadingButton = ({ 
  children, 
  loading = false, 
  disabled = false, 
  onClick,
  className = '',
  ...props 
}) => {
  return (
    <button
      onClick={onClick}
      disabled={loading || disabled}
      className={classNames(
        'relative inline-flex items-center justify-center',
        loading && 'cursor-not-allowed',
        className
      )}
      {...props}
    >
      {loading && (
        <LoadingSpinner 
          size="sm" 
          color="white" 
          className="absolute left-1/2 top-1/2 transform -translate-x-1/2 -translate-y-1/2" 
        />
      )}
      <span className={loading ? 'invisible' : 'visible'}>
        {children}
      </span>
    </button>
  )
}

const LoadingCard = () => {
  return (
    <div className="animate-pulse">
      <div className="bg-gray-200 rounded-lg h-32 w-full mb-4"></div>
      <div className="space-y-2">
        <div className="bg-gray-200 rounded h-4 w-3/4"></div>
        <div className="bg-gray-200 rounded h-4 w-1/2"></div>
      </div>
    </div>
  )
}

const LoadingMessage = () => {
  return (
    <div className="flex items-start space-x-3 p-4">
      <div className="flex-shrink-0">
        <div className="h-8 w-8 bg-gray-200 rounded-full animate-pulse"></div>
      </div>
      <div className="flex-1 space-y-2">
        <div className="bg-gray-200 rounded h-4 w-3/4 animate-pulse"></div>
        <div className="bg-gray-200 rounded h-4 w-1/2 animate-pulse"></div>
      </div>
    </div>
  )
}

export {
  LoadingSpinner,
  LoadingScreen,
  LoadingButton,
  LoadingCard,
  LoadingMessage,
}

export default LoadingSpinner
