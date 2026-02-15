import { Loader2 } from 'lucide-react';

export function LoadingMessage() {
  return (
    <div className="flex items-start space-x-4 p-4 bg-gray-50 dark:bg-gray-800/50 animate-fade-in">
      <div className="flex-shrink-0 w-8 h-8 rounded-full bg-gray-200 dark:bg-gray-700 flex items-center justify-center">
        <Loader2 className="w-5 h-5 text-gray-600 dark:text-gray-400 animate-spin" />
      </div>
      <div className="flex-1">
        <div className="flex items-center space-x-2 mb-1">
          <span className="text-sm font-semibold text-gray-900 dark:text-white">
            CBNI Assistant
          </span>
        </div>
        <p className="text-gray-600 dark:text-gray-400 italic">
          AI is thinking...
        </p>
      </div>
    </div>
  );
}

