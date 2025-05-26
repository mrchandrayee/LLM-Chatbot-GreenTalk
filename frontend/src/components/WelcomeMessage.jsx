import { useChatStore } from '../store/chatStore'

const WelcomeMessage = () => {
  const { sendMessage, selectedLanguage } = useChatStore()

  const sampleQuestions = [
    {
      en: "What are the key provisions of the Environment Protection Act, 1986?",
      hi: "पर्यावरण संरक्षण अधिनियम, 1986 के मुख्य प्रावधान क्या हैं?",
      category: "legislation"
    },
    {
      en: "How do I obtain environmental clearance for my business?",
      hi: "मैं अपने व्यवसाय के लिए पर्यावरणीय मंजूरी कैसे प्राप्त करूं?",
      category: "business"
    },
    {
      en: "What are the waste management rules in India?",
      hi: "भारत में अपशिष्ट प्रबंधन नियम क्या हैं?",
      category: "waste"
    },
    {
      en: "Tell me about India's climate change commitments",
      hi: "भारत की जलवायु परिवर्तन प्रतिबद्धताओं के बारे में बताएं",
      category: "climate"
    }
  ]

  const handleQuestionClick = (question) => {
    const text = question[selectedLanguage] || question.en
    sendMessage(text)
  }

  return (
    <div className="flex flex-col items-center justify-center h-full px-4 py-8">
      <div className="max-w-2xl mx-auto text-center">
        {/* Logo and Welcome */}
        <div className="mb-8">
          <div className="mx-auto h-16 w-16 rounded-full bg-green-600 flex items-center justify-center mb-4">
            <svg className="h-8 w-8 text-white" fill="none" viewBox="0 0 24 24" strokeWidth="1.5" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" d="M11.42 15.17L17.25 21A2.652 2.652 0 0021 17.25l-5.877-5.877M11.42 15.17l2.496-3.03c.317-.384.74-.626 1.208-.766M11.42 15.17l-4.655 5.653a2.548 2.548 0 11-3.586-3.586l6.837-5.63m5.108-.233c.55-.164 1.163-.188 1.743-.14a4.5 4.5 0 004.486-6.336l-3.276 3.277a3.004 3.004 0 01-2.25-2.25l3.276-3.276a4.5 4.5 0 00-6.336 4.486c.091 1.076-.071 2.264-.904 2.95l-.102.085m-1.745 1.437L5.909 7.5H4.5L2.25 3.75l1.5-1.5L7.5 4.5v1.409l4.26 4.26m-1.745 1.437l1.745-1.437m6.615 8.206L15.75 15.75M4.867 19.125h.008v.008h-.008v-.008z" />
            </svg>
          </div>
          <h1 className="text-3xl font-bold text-gray-900 mb-2">
            {selectedLanguage === 'hi' 
              ? 'पर्यावरण दिशानिर्देश सहायक' 
              : 'Environmental Guidelines Assistant'
            }
          </h1>
          <p className="text-lg text-gray-600">
            {selectedLanguage === 'hi'
              ? 'भारत के पर्यावरणीय कानूनों, नियमों और अनुपालन आवश्यकताओं के बारे में तुरंत जानकारी प्राप्त करें।'
              : 'Get instant information about India\'s environmental laws, regulations, and compliance requirements.'
            }
          </p>
        </div>

        {/* Features */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <div className="text-center p-4">
            <div className="mx-auto h-12 w-12 rounded-lg bg-blue-100 flex items-center justify-center mb-3">
              <svg className="h-6 w-6 text-blue-600" fill="none" viewBox="0 0 24 24" strokeWidth="1.5" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" d="M12 6.042A8.967 8.967 0 006 3.75c-1.052 0-2.062.18-3 .512v14.25A8.987 8.987 0 016 18c2.305 0 4.408.867 6 2.292m0-14.25a8.966 8.966 0 016-2.292c1.052 0 2.062.18 3 .512v14.25A8.987 8.987 0 0118 18a8.967 8.967 0 00-6 2.292m0-14.25v14.25" />
              </svg>
            </div>
            <h3 className="font-semibold text-gray-900 mb-1">
              {selectedLanguage === 'hi' ? 'व्यापक कानूनी ज्ञान' : 'Comprehensive Legal Knowledge'}
            </h3>
            <p className="text-sm text-gray-600">
              {selectedLanguage === 'hi' 
                ? 'सभी प्रमुख पर्यावरणीय अधिनियमों और नियमों तक पहुंच'
                : 'Access to all major environmental acts and regulations'
              }
            </p>
          </div>

          <div className="text-center p-4">
            <div className="mx-auto h-12 w-12 rounded-lg bg-green-100 flex items-center justify-center mb-3">
              <svg className="h-6 w-6 text-green-600" fill="none" viewBox="0 0 24 24" strokeWidth="1.5" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" d="M2.25 12.76c0 1.6 1.123 2.994 2.707 3.227 1.087.16 2.185.283 3.293.369V21l4.076-4.076a1.526 1.526 0 011.037-.443 48.282 48.282 0 005.68-.494c1.584-.233 2.707-1.626 2.707-3.228V6.741c0-1.602-1.123-2.995-2.707-3.228A48.394 48.394 0 0012 3c-2.392 0-4.744.175-7.043.513C3.373 3.746 2.25 5.14 2.25 6.741v6.018z" />
              </svg>
            </div>
            <h3 className="font-semibold text-gray-900 mb-1">
              {selectedLanguage === 'hi' ? 'बहुभाषी समर्थन' : 'Multilingual Support'}
            </h3>
            <p className="text-sm text-gray-600">
              {selectedLanguage === 'hi' 
                ? 'हिंदी और अन्य भारतीय भाषाओं में सहायता'
                : 'Support in Hindi and other Indian languages'
              }
            </p>
          </div>

          <div className="text-center p-4">
            <div className="mx-auto h-12 w-12 rounded-lg bg-purple-100 flex items-center justify-center mb-3">
              <svg className="h-6 w-6 text-purple-600" fill="none" viewBox="0 0 24 24" strokeWidth="1.5" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" d="M9 12.75L11.25 15 15 9.75m-3-7.036A11.959 11.959 0 013.598 6 11.99 11.99 0 003 9.749c0 5.592 3.824 10.29 9 11.623 5.176-1.332 9-6.03 9-11.623 0-1.31-.21-2.571-.598-3.751h-.152c-3.196 0-6.1-1.248-8.25-3.285z" />
              </svg>
            </div>
            <h3 className="font-semibold text-gray-900 mb-1">
              {selectedLanguage === 'hi' ? 'अनुपालन मार्गदर्शन' : 'Compliance Guidance'}
            </h3>
            <p className="text-sm text-gray-600">
              {selectedLanguage === 'hi' 
                ? 'व्यवसायों के लिए चरणबद्ध अनुपालन सहायता'
                : 'Step-by-step compliance assistance for businesses'
              }
            </p>
          </div>
        </div>

        {/* Sample Questions */}
        <div className="text-left">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">
            {selectedLanguage === 'hi' ? 'नमूना प्रश्न:' : 'Sample Questions:'}
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
            {sampleQuestions.map((question, index) => (
              <button
                key={index}
                onClick={() => handleQuestionClick(question)}
                className="text-left p-4 bg-gray-50 hover:bg-gray-100 rounded-lg border border-gray-200 transition-colors duration-200"
              >
                <div className="flex items-start space-x-3">
                  <div className={`p-2 rounded-lg ${
                    question.category === 'legislation' ? 'bg-blue-100' :
                    question.category === 'business' ? 'bg-green-100' :
                    question.category === 'waste' ? 'bg-yellow-100' :
                    'bg-purple-100'
                  }`}>
                    {question.category === 'legislation' && (
                      <svg className="h-4 w-4 text-blue-600" fill="none" viewBox="0 0 24 24" strokeWidth="1.5" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" d="M12 6.042A8.967 8.967 0 006 3.75c-1.052 0-2.062.18-3 .512v14.25A8.987 8.987 0 016 18c2.305 0 4.408.867 6 2.292m0-14.25a8.966 8.966 0 016-2.292c1.052 0 2.062.18 3 .512v14.25A8.987 8.987 0 0118 18a8.967 8.967 0 00-6 2.292m0-14.25v14.25" />
                      </svg>
                    )}
                    {question.category === 'business' && (
                      <svg className="h-4 w-4 text-green-600" fill="none" viewBox="0 0 24 24" strokeWidth="1.5" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" d="M2.25 21h19.5m-18-18v18m10.5-18v18m6-13.5V21M6.75 6.75h.75m-.75 3h.75m-.75 3h.75m3-6h.75m-.75 3h.75m-.75 3h.75M6.75 21v-3.375c0-.621.504-1.125 1.125-1.125h2.25c.621 0 1.125.504 1.125 1.125V21M3 3h12m-.75 4.5H21m-3.75 3.75h.75m-.75 3h.75m-.75 3h.75m-3.75-16.5h.75m-.75 3h.75m-.75 3h.75m3-6h.75m-.75 3h.75m-.75 3h.75" />
                      </svg>
                    )}
                    {question.category === 'waste' && (
                      <svg className="h-4 w-4 text-yellow-600" fill="none" viewBox="0 0 24 24" strokeWidth="1.5" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" d="m14.74 9-.346 9m-4.788 0L9.26 9m9.968-3.21c.342.052.682.107 1.022.166m-1.022-.165L18.16 19.673a2.25 2.25 0 01-2.244 2.077H8.084a2.25 2.25 0 01-2.244-2.077L4.772 5.79m14.456 0a48.108 48.108 0 00-3.478-.397m-12 .562c.34-.059.68-.114 1.022-.165m0 0a48.11 48.11 0 013.478-.397m7.5 0v-.916c0-1.18-.91-2.164-2.09-2.201a51.964 51.964 0 00-3.32 0c-1.18.037-2.09 1.022-2.09 2.201v.916m7.5 0a48.667 48.667 0 00-7.5 0" />
                      </svg>
                    )}
                    {question.category === 'climate' && (
                      <svg className="h-4 w-4 text-purple-600" fill="none" viewBox="0 0 24 24" strokeWidth="1.5" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" d="M12.75 3.03v.568c0 .334.148.65.405.864l1.068.89c.442.369.535 1.01.216 1.49l-.51.766a2.25 2.25 0 01-1.161.886l-.143.048a1.107 1.107 0 00-.57 1.664c.369.555.169 1.307-.427 1.605L9 13.125l.423 1.059a.956.956 0 01-1.652.928l-.679-.906a1.125 1.125 0 00-1.906.172L4.5 15.75l-.612.153M12.75 3.031a9 9 0 00-8.862 12.872M12.75 3.031a9 9 0 016.69 14.036m0 0l-.177-.529A2.25 2.25 0 0017.128 15H16.5l-.324-.324a1.453 1.453 0 00-2.328.377l-.036.073a1.586 1.586 0 01-.982.816l-.99.282c-.55.157-.894.702-.8 1.267l.073.438c.08.474.49.821.97.821.846 0 1.598.542 1.865 1.345l.215.643m5.276-3.67a9.012 9.012 0 01-5.276 3.67m0 0a9 9 0 01-10.275-4.835M15.75 9c0 .896-.393 1.7-1.016 2.25" />
                      </svg>
                    )}
                  </div>
                  <div className="flex-1">
                    <p className="text-sm font-medium text-gray-900">
                      {question[selectedLanguage] || question.en}
                    </p>
                  </div>
                </div>
              </button>
            ))}
          </div>
        </div>

        {/* Footer Note */}
        <div className="mt-8 p-4 bg-blue-50 rounded-lg">
          <p className="text-sm text-blue-800">
            {selectedLanguage === 'hi'
              ? '💡 मैं भारत के पर्यावरणीय कानूनों और नियमों पर आधारित जानकारी प्रदान करता हूं। कानूनी सलाह के लिए किसी योग्य वकील से संपर्क करें।'
              : '💡 I provide information based on India\'s environmental laws and regulations. For legal advice, please consult a qualified lawyer.'
            }
          </p>
        </div>
      </div>
    </div>
  )
}

export default WelcomeMessage
