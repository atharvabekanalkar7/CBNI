# CBNI Frontend - Chat Interface

A clean, minimal chat-style AI assistant for Campus Bureaucracy Navigation Intelligence.

## Features

- 💬 **Chat Interface** - Clean conversation UI similar to ChatGPT
- 📝 **Natural Language Input** - Simply describe your issue
- 📚 **Chat History** - All conversations saved and accessible
- 🌙 **Dark Mode** - Full dark mode support
- 📱 **Responsive** - Works on mobile and desktop
- ⚡ **Fast** - Built with Vite for lightning-fast performance
- 🎨 **Minimal Design** - Clean, professional interface

## Tech Stack

- **React 18** - UI library
- **TypeScript** - Type safety
- **Vite** - Build tool and dev server
- **Tailwind CSS** - Utility-first styling
- **Lucide React** - Icon library

## Getting Started

### Prerequisites

- Node.js 18+ and npm/yarn/pnpm
- Backend API running on `http://localhost:8000` (or configure via `.env`)

### Installation

1. Install dependencies:

```bash
npm install
# or
yarn install
# or
pnpm install
```

2. Create `.env` file (optional, defaults to `http://localhost:8000`):

```bash
cp .env.example .env
```

Edit `.env` if your API is running on a different URL:

```
VITE_API_URL=http://localhost:8000
```

3. Start the development server:

```bash
npm run dev
# or
yarn dev
# or
pnpm dev
```

The app will be available at `http://localhost:3000`

### Building for Production

```bash
npm run build
# or
yarn build
# or
pnpm build
```

The built files will be in the `dist` directory.

### Preview Production Build

```bash
npm run preview
# or
yarn preview
# or
pnpm preview
```

## Usage

### Starting a Conversation

1. Type your campus bureaucracy issue in the input box
2. Press Enter or click Send
3. AI will generate a step-by-step execution plan
4. Continue the conversation or start a new chat

### Chat History

- All conversations are automatically saved
- Access previous chats from the left sidebar
- Click "New Chat" to start fresh
- Delete chats by hovering and clicking the trash icon

### Example Input

```
I lost my student ID two days before final exams; I need to sit for the exam tomorrow but don't have the card.
```

## Project Structure

```
frontend-react/
├── src/
│   ├── components/       # React components
│   │   ├── ChatMessage.tsx
│   │   ├── ChatInput.tsx
│   │   ├── ChatHistory.tsx
│   │   ├── ChatHeader.tsx
│   │   ├── LoadingMessage.tsx
│   │   └── DarkModeToggle.tsx
│   ├── utils/            # Utilities
│   │   └── chatStorage.ts
│   ├── services/         # API services
│   │   └── api.ts
│   ├── types/            # TypeScript types
│   │   └── index.ts
│   ├── App.tsx           # Main app component
│   ├── main.tsx          # Entry point
│   └── index.css          # Global styles
├── public/               # Static assets
├── index.html            # HTML template
├── vite.config.ts        # Vite configuration
├── tailwind.config.js    # Tailwind configuration
└── package.json
```

## API Integration

The frontend expects the backend API to be running and exposes:

- `POST /generate` - Generate execution plan
  - Request: `{ description: string }`
  - Response: `{ answer?: string, output?: ExecutionPlan }`

See `src/services/api.ts` for the API client implementation.

## Features in Detail

### Chat Interface
- Clean message layout with user/AI distinction
- Smooth animations
- Auto-scroll to latest message
- Timestamps on messages

### Input Area
- Single textarea input
- Enter to send, Shift+Enter for new line
- Auto-resizing textarea
- Loading state during API calls

### Response Formatting
- Automatically detects structured JSON
- Renders step-by-step instructions
- Formats numbered lists
- Displays plain text responses

### Chat History
- Left sidebar (collapsible on mobile)
- Shows chat previews with message count
- Click to reopen any conversation
- Delete functionality
- Persisted in localStorage

### Error Handling
- Friendly error messages
- Network error detection
- Retry capability

## Customization

### Colors

Edit `tailwind.config.js` to customize the color scheme:

```js
colors: {
  primary: {
    // Your color palette
  }
}
```

### API URL

Set `VITE_API_URL` in `.env` file or it defaults to `http://localhost:8000`.

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## License

MIT

## Contributing

This is a production-ready frontend. Feel free to customize and extend as needed.
