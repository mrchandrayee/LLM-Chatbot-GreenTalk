// Language configuration and utilities
export const languages = {
  en: {
    code: 'en',
    name: 'English',
    nativeName: 'English',
    rtl: false,
  },
  hi: {
    code: 'hi',
    name: 'Hindi',
    nativeName: 'हिंदी',
    rtl: false,
  },
  bn: {
    code: 'bn',
    name: 'Bengali',
    nativeName: 'বাংলা',
    rtl: false,
  },
  ta: {
    code: 'ta',
    name: 'Tamil',
    nativeName: 'தமிழ்',
    rtl: false,
  },
  te: {
    code: 'te',
    name: 'Telugu',
    nativeName: 'తెలుగు',
    rtl: false,
  },
  mr: {
    code: 'mr',
    name: 'Marathi',
    nativeName: 'मराठी',
    rtl: false,
  },
  gu: {
    code: 'gu',
    name: 'Gujarati',
    nativeName: 'ગુજરાતી',
    rtl: false,
  },
  kn: {
    code: 'kn',
    name: 'Kannada',
    nativeName: 'ಕನ್ನಡ',
    rtl: false,
  },
  ml: {
    code: 'ml',
    name: 'Malayalam',
    nativeName: 'മലയാളം',
    rtl: false,
  },
  pa: {
    code: 'pa',
    name: 'Punjabi',
    nativeName: 'ਪੰਜਾਬੀ',
    rtl: false,
  },
}

export const getLanguageOptions = () => {
  return Object.values(languages).map(lang => ({
    value: lang.code,
    label: `${lang.nativeName} (${lang.name})`,
    nativeName: lang.nativeName,
    englishName: lang.name,
  }))
}

export const getLanguageName = (code, native = false) => {
  const lang = languages[code]
  if (!lang) return code
  return native ? lang.nativeName : lang.name
}

export const isRTL = (languageCode) => {
  const lang = languages[languageCode]
  return lang ? lang.rtl : false
}

export const formatDateTime = (date, languageCode = 'en') => {
  const dateObj = new Date(date)
  
  const options = {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  }

  try {
    return dateObj.toLocaleDateString(languageCode, options)
  } catch {
    return dateObj.toLocaleDateString('en', options)
  }
}

export const truncateText = (text, maxLength = 50) => {
  if (!text || text.length <= maxLength) return text
  return text.slice(0, maxLength) + '...'
}
