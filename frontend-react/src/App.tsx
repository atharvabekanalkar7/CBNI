import { useState, useEffect, useRef } from 'react';
import { ChatHeader } from './components/ChatHeader';
import { ChatHistory } from './components/ChatHistory';
import { ChatMessage } from './components/ChatMessage';
import { ChatInput } from './components/ChatInput';
import { LoadingMessage } from './components/LoadingMessage';
import { WelcomeScreen } from './components/WelcomeScreen';
import { sendMessage } from './services/api';
import {
  loadChatHistory,
  saveChat,
  createNewChat,
  addMessageToChat,
  deleteChat as deleteChatFromStorage,
} from './utils/chatStorage';
import type { ChatMessage as ChatMessageType, ChatHistory as ChatHistoryType, GenerateResponse } from './types';

function App() {
  const [currentChat, setCurrentChat] = useState<ChatHistoryType | null>(null);
  const [history, setHistory] = useState<ChatHistoryType[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const chatContainerRef = useRef<HTMLDivElement>(null);

  // Load chat history on mount
  useEffect(() => {
    const loadedHistory = loadChatHistory();
    setHistory(loadedHistory);

    // Create new chat if no history exists
    if (loadedHistory.length === 0) {
      const newChat = createNewChat();
      setCurrentChat(newChat);
    } else {
      // Load most recent chat
      setCurrentChat(loadedHistory[0]);
    }
  }, []);

  // Auto-scroll to bottom when messages change
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [currentChat?.messages, isLoading]);

  const handleSendMessage = async (content: string) => {
    if (!currentChat) return;

    // Create user message
    const userMessage: ChatMessageType = {
      id: Date.now().toString(),
      role: 'user',
      content,
      timestamp: new Date(),
    };

    // Add user message immediately
    const updatedChat = addMessageToChat(currentChat, userMessage);
    setCurrentChat(updatedChat);
    setIsLoading(true);
    setError(null);

    try {
      // Call API
      const response: GenerateResponse = await sendMessage(content);

      // Create assistant message
      const assistantMessage: ChatMessageType = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: response.answer || 'I apologize, but I couldn\'t generate a response. Please try again.',
        timestamp: new Date(),
      };

      // Add assistant message
      const finalChat = addMessageToChat(updatedChat, assistantMessage);
      setCurrentChat(finalChat);

      // Save to history
      saveChat(finalChat);
      const updatedHistory = loadChatHistory();
      setHistory(updatedHistory);
    } catch (err: any) {
      // User-friendly error message
      const errorMsg = 'Something went wrong. Please try again.';
      setError(errorMsg);
      
      // Add friendly error message to chat
      const errorMessage: ChatMessageType = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: errorMsg,
        timestamp: new Date(),
      };
      const errorChat = addMessageToChat(updatedChat, errorMessage);
      setCurrentChat(errorChat);
      
      // Save error chat to history
      saveChat(errorChat);
      const updatedHistory = loadChatHistory();
      setHistory(updatedHistory);
    } finally {
      setIsLoading(false);
    }
  };

  const handleNewChat = () => {
    const newChat = createNewChat();
    setCurrentChat(newChat);
    setError(null);
    setSidebarOpen(false);
  };

  const handleSelectChat = (chatId: string) => {
    const chat = history.find(c => c.id === chatId);
    if (chat) {
      setCurrentChat(chat);
      setError(null);
      setSidebarOpen(false);
    }
  };

  const handleDeleteChat = (chatId: string) => {
    const updatedHistory = deleteChatFromStorage(chatId);
    setHistory(updatedHistory);

    // If deleted chat was current, switch to new chat
    if (currentChat?.id === chatId) {
      if (updatedHistory.length > 0) {
        setCurrentChat(updatedHistory[0]);
      } else {
        const newChat = createNewChat();
        setCurrentChat(newChat);
      }
    }
  };

  return (
    <div className="flex h-screen bg-gray-50 dark:bg-gray-900 overflow-hidden">
      {/* Sidebar */}
      <ChatHistory
        history={history}
        currentChatId={currentChat?.id || null}
        onSelectChat={handleSelectChat}
        onDeleteChat={handleDeleteChat}
        onNewChat={handleNewChat}
        isOpen={sidebarOpen}
        onClose={() => setSidebarOpen(false)}
      />

      {/* Main Chat Area */}
      <div className="flex-1 flex flex-col min-w-0">
        <ChatHeader onToggleSidebar={() => setSidebarOpen(!sidebarOpen)} />

        {/* Messages */}
        <div
          ref={chatContainerRef}
          className="flex-1 overflow-y-auto"
        >
          {currentChat && currentChat.messages.length === 0 ? (
            <WelcomeScreen onGetStarted={() => {
              // Focus on input when user clicks "Start Chatting"
              const input = document.querySelector('textarea');
              input?.focus();
            }} />
          ) : (
            <div>
              {currentChat?.messages
                .filter((message) => message && message.id && message.content)
                .map((message) => (
                  <ChatMessage key={message.id} message={message} />
                ))}
              {isLoading && <LoadingMessage />}
              {error && !isLoading && (
                <div className="p-4 bg-red-50 dark:bg-red-900/20 border-l-4 border-red-500">
                  <p className="text-sm text-red-800 dark:text-red-200">{error}</p>
                </div>
              )}
              <div ref={messagesEndRef} />
            </div>
          )}
        </div>

        {/* Input */}
        <ChatInput onSend={handleSendMessage} isLoading={isLoading} />
      </div>
    </div>
  );
}

export default App;
