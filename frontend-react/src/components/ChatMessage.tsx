import { User, Bot } from 'lucide-react';
import type { ChatMessage as ChatMessageType } from '../types';

interface ChatMessageProps {
  message: ChatMessageType;
}

function formatResponse(content: string | undefined | null): React.ReactNode {
  // Handle undefined/null/empty content
  if (!content || typeof content !== 'string') {
    return (
      <p className="text-gray-500 dark:text-gray-400 italic">
        No response available.
      </p>
    );
  }

  // Format step-by-step instructions
  const lines = content.split('\n').filter(line => line.trim());
  
  // Check if it's numbered steps
  const hasNumberedSteps = lines.some(line => /^\d+[\.\)]\s/.test(line.trim()));
  
  if (hasNumberedSteps) {
    return (
      <div className="space-y-3">
        {lines.map((line, idx) => {
          const trimmed = line.trim();
          if (!trimmed) return null;
          
          // Check if it's a numbered step
          const stepMatch = trimmed.match(/^(\d+)[\.\)]\s(.+)$/);
          if (stepMatch) {
            const [, stepNum, stepText] = stepMatch;
            return (
              <div key={idx} className="flex items-start space-x-3">
                <div className="flex-shrink-0 w-8 h-8 rounded-full bg-primary-100 dark:bg-primary-900 flex items-center justify-center">
                  <span className="text-sm font-semibold text-primary-600 dark:text-primary-400">
                    {stepNum}
                  </span>
                </div>
                <p className="text-gray-700 dark:text-gray-300 flex-1 leading-relaxed">
                  {stepText}
                </p>
              </div>
            );
          }
          
          // Regular text line
          return (
            <p key={idx} className="text-gray-700 dark:text-gray-300 whitespace-pre-wrap leading-relaxed">
              {trimmed}
            </p>
          );
        })}
      </div>
    );
  }

  // Regular paragraph text
  return (
    <p className="text-gray-700 dark:text-gray-300 whitespace-pre-wrap leading-relaxed">
      {content}
    </p>
  );
}

export function ChatMessage({ message }: ChatMessageProps) {
  // Safety check
  if (!message) {
    return null;
  }

  const isUser = message.role === 'user';

  return (
    <div
      className={`flex items-start space-x-4 p-4 animate-slide-up ${
        isUser ? 'bg-white dark:bg-gray-800' : 'bg-gray-50 dark:bg-gray-800/50'
      }`}
    >
      <div
        className={`flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center ${
          isUser
            ? 'bg-primary-600 text-white'
            : 'bg-gray-200 dark:bg-gray-700 text-gray-700 dark:text-gray-300'
        }`}
      >
        {isUser ? (
          <User className="w-5 h-5" />
        ) : (
          <Bot className="w-5 h-5" />
        )}
      </div>

      <div className="flex-1 min-w-0">
        <div className="flex items-center space-x-2 mb-1">
          <span className="text-sm font-semibold text-gray-900 dark:text-white">
            {isUser ? 'You' : 'CBNI Assistant'}
          </span>
          <span className="text-xs text-gray-500 dark:text-gray-400">
            {message.timestamp?.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) || ''}
          </span>
        </div>
        <div className="prose prose-sm dark:prose-invert max-w-none">
          {formatResponse(message?.content)}
        </div>
      </div>
    </div>
  );
}

