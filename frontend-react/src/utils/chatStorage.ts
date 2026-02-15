import type { ChatHistory, ChatMessage } from '../types';

const STORAGE_KEY = 'cbni_chat_history';
const MAX_HISTORY = 50; // Maximum number of saved chats

export function saveChatHistory(history: ChatHistory[]): void {
  try {
    const data = history.map(chat => ({
      ...chat,
      createdAt: chat.createdAt.toISOString(),
      updatedAt: chat.updatedAt.toISOString(),
      messages: chat.messages.map(msg => ({
        ...msg,
        timestamp: msg.timestamp.toISOString(),
      })),
    }));
    localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
  } catch (error) {
    console.error('Failed to save chat history:', error);
  }
}

export function loadChatHistory(): ChatHistory[] {
  try {
    const data = localStorage.getItem(STORAGE_KEY);
    if (!data) return [];

    const parsed = JSON.parse(data) as any[];
    if (!Array.isArray(parsed)) return [];
    
    return parsed
      .filter(chat => chat && chat.id && Array.isArray(chat.messages))
      .map(chat => ({
        id: String(chat.id),
        title: String(chat.title || 'New Chat'),
        messages: (chat.messages || [])
          .filter((msg: any) => msg && msg.id && msg.content && msg.role)
          .map((msg: any) => ({
            id: String(msg.id),
            role: msg.role === 'user' || msg.role === 'assistant' ? msg.role : 'assistant',
            content: String(msg.content || ''),
            timestamp: msg.timestamp ? new Date(msg.timestamp) : new Date(),
          })),
        createdAt: chat.createdAt ? new Date(chat.createdAt) : new Date(),
        updatedAt: chat.updatedAt ? new Date(chat.updatedAt) : new Date(),
      })) as ChatHistory[];
  } catch (error) {
    console.error('Failed to load chat history:', error);
    return [];
  }
}

export function createNewChat(): ChatHistory {
  return {
    id: Date.now().toString(),
    title: 'New Chat',
    messages: [],
    createdAt: new Date(),
    updatedAt: new Date(),
  };
}

export function addMessageToChat(
  chat: ChatHistory,
  message: ChatMessage
): ChatHistory {
  // Validate inputs
  if (!chat || !message || !message.id || !message.content) {
    return chat;
  }

  const updated = {
    ...chat,
    messages: [...(chat.messages || []), message],
    updatedAt: new Date(),
  };

  // Update title from first user message if it's still "New Chat"
  if (updated.title === 'New Chat' && message.role === 'user' && message.content) {
    const titleText = String(message.content).trim();
    updated.title = titleText.substring(0, 50) + (titleText.length > 50 ? '...' : '');
  }

  return updated;
}

export function deleteChat(chatId: string): ChatHistory[] {
  const history = loadChatHistory();
  const filtered = history.filter(chat => chat.id !== chatId);
  saveChatHistory(filtered);
  return filtered;
}

export function saveChat(chat: ChatHistory): void {
  const history = loadChatHistory();
  const index = history.findIndex(c => c.id === chat.id);

  if (index >= 0) {
    history[index] = chat;
  } else {
    history.unshift(chat);
    // Keep only MAX_HISTORY most recent chats
    if (history.length > MAX_HISTORY) {
      history.splice(MAX_HISTORY);
    }
  }

  saveChatHistory(history);
}

