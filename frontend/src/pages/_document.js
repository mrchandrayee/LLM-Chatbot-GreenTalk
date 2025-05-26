import { Html, Head, Main, NextScript } from 'next/document'

export default function Document() {
  return (
    <Html lang="en">
      <Head>
        <meta name="description" content="GreenTalk AI - Your AI Assistant for Environmental Guidelines in India" />
        <meta name="keywords" content="environmental guidelines, India, AI chatbot, pollution control, sustainability" />
        <meta name="author" content="GreenTalk AI Team" />
        <link rel="icon" href="/favicon.ico" />
        
        {/* Open Graph meta tags */}
        <meta property="og:title" content="GreenTalk AI - Environmental Guidelines Assistant" />
        <meta property="og:description" content="AI-powered chatbot for Indian environmental regulations and compliance" />
        <meta property="og:type" content="website" />
        <meta property="og:image" content="/og-image.png" />
        
        {/* Twitter Card meta tags */}
        <meta name="twitter:card" content="summary_large_image" />
        <meta name="twitter:title" content="GreenTalk AI" />
        <meta name="twitter:description" content="AI-powered environmental guidelines assistant for India" />
        
        {/* Preconnect to external domains for performance */}
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="true" />
        
        {/* Google Fonts */}
        <link 
          href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" 
          rel="stylesheet" 
        />
      </Head>
      <body className="font-inter antialiased">
        <Main />
        <NextScript />
      </body>
    </Html>
  )
}
