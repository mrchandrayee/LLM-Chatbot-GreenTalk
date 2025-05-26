# Frontend - Environmental Guidelines Chatbot

Next.js frontend for the Environmental Guidelines LLM Chatbot.

## Setup

1. Install Node.js 16+ and npm/yarn
2. Install dependencies:
```bash
npm install
# or
yarn install
```

3. Set up environment variables:
```bash
cp .env.example .env.local
```

4. Run the development server:
```bash
npm run dev
# or
yarn dev
```

5. Open [http://localhost:3000](http://localhost:3000) in your browser

## Features

- **Responsive Design**: Mobile-first responsive design with Tailwind CSS
- **Multi-language Support**: Support for major Indian languages
- **Real-time Chat**: Interactive chat interface with typing indicators
- **Document Search**: Search through environmental regulations
- **User Authentication**: Secure login/registration system
- **Chat History**: Persistent chat sessions
- **Feedback System**: User feedback and rating system

## Tech Stack

- **Framework**: Next.js 14
- **Styling**: Tailwind CSS
- **UI Components**: Headless UI, Heroicons
- **State Management**: React Context/Zustand
- **HTTP Client**: Axios
- **Authentication**: JWT tokens
- **Internationalization**: next-i18next

## Project Structure

```
├── src/
│   ├── components/          # Reusable components
│   ├── pages/              # Next.js pages
│   ├── hooks/              # Custom React hooks
│   ├── services/           # API services
│   ├── store/              # State management
│   ├── styles/             # Global styles
│   └── utils/              # Utility functions
├── public/                 # Static files
└── locales/               # Translation files
```

## Environment Variables

- `NEXT_PUBLIC_API_URL` - Backend API URL
- `NEXT_PUBLIC_APP_NAME` - Application name
- `NEXT_PUBLIC_SUPPORTED_LANGUAGES` - Comma-separated language codes
