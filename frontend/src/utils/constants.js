// Constants for the application
export const APP_CONFIG = {
  name: 'GreenTalk AI',
  version: '1.0.0',
  description: 'Your AI Assistant for Environmental Guidelines in India',
  author: 'GreenTalk AI Team',
  contact: {
    email: 'support@greentalk-ai.com',
    website: 'https://greentalk-ai.com',
  },
}

export const API_ENDPOINTS = {
  auth: {
    login: '/auth/login',
    register: '/auth/register',
    logout: '/auth/logout',
    profile: '/auth/profile',
    me: '/auth/me',
  },
  chat: {
    message: '/chat/message',
    sessions: '/chat/sessions',
    suggestions: '/chat/suggestions',
    analytics: '/chat/analytics',
  },
  documents: {
    search: '/documents/search',
    get: '/documents',
  },
  translate: '/translate',
}

export const USER_TYPES = {
  CITIZEN: 'citizen',
  BUSINESS: 'business',
  NGO: 'ngo',
  GOVERNMENT: 'government',
  RESEARCHER: 'researcher',
  STUDENT: 'student',
  VISITOR: 'visitor',
}

export const USER_TYPE_LABELS = {
  [USER_TYPES.CITIZEN]: 'Citizen',
  [USER_TYPES.BUSINESS]: 'Business',
  [USER_TYPES.NGO]: 'NGO',
  [USER_TYPES.GOVERNMENT]: 'Government Official',
  [USER_TYPES.RESEARCHER]: 'Researcher',
  [USER_TYPES.STUDENT]: 'Student',
  [USER_TYPES.VISITOR]: 'Visitor',
}

export const DEMO_CREDENTIALS = {
  [USER_TYPES.CITIZEN]: {
    email: 'citizen@demo.com',
    password: 'demo123',
    name: 'Demo Citizen',
  },
  [USER_TYPES.BUSINESS]: {
    email: 'business@demo.com',
    password: 'demo123',
    name: 'Demo Business User',
  },
  [USER_TYPES.GOVERNMENT]: {
    email: 'gov@demo.com',
    password: 'demo123',
    name: 'Demo Government Official',
  },
}

export const SAMPLE_QUESTIONS = {
  en: [
    "What are the latest pollution control norms for industries in India?",
    "How can I get environmental clearance for my construction project?",
    "What are the penalties for violating the Air Pollution Control Act?",
    "Tell me about India's climate change action plan",
    "What are the waste management rules for businesses?",
    "How to report environmental violations to authorities?",
  ],
  hi: [
    "भारत में उद्योगों के लिए नवीनतम प्रदूषण नियंत्रण मानदंड क्या हैं?",
    "मैं अपने निर्माण प्रोजेक्ट के लिए पर्यावरणीय मंजूरी कैसे प्राप्त कर सकता हूं?",
    "वायु प्रदूषण नियंत्रण अधिनियम का उल्लंघन करने पर क्या दंड हैं?",
    "भारत की जलवायु परिवर्तन कार्य योजना के बारे में बताएं",
    "व्यवसायों के लिए अपशिष्ट प्रबंधन नियम क्या हैं?",
    "अधिकारियों को पर्यावरणीय उल्लंघन की रिपोर्ट कैसे करें?",
  ],
}

export const MESSAGE_TYPES = {
  USER: 'user',
  ASSISTANT: 'assistant',
  SYSTEM: 'system',
}

export const CHAT_ACTIONS = {
  SEND_MESSAGE: 'sendMessage',
  TYPING: 'typing',
  CLEAR_CHAT: 'clearChat',
  EXPORT_CHAT: 'exportChat',
}

export const STORAGE_KEYS = {
  TOKEN: 'token',
  USER: 'user',
  LANGUAGE: 'language',
  THEME: 'theme',
  CHAT_SESSIONS: 'chatSessions',
}

export const LIMITS = {
  MAX_MESSAGE_LENGTH: 2000,
  MAX_SESSIONS: 50,
  MAX_MESSAGES_PER_SESSION: 100,
  SESSION_TIMEOUT: 30 * 60 * 1000, // 30 minutes
}

export const ROUTES = {
  HOME: '/',
  CHAT: '/chat',
  AUTH: '/auth',
  PROFILE: '/profile',
  LOGIN: '/auth?mode=login',
  REGISTER: '/auth?mode=register',
}
