import { Loader2, Sparkles } from 'lucide-react';

export function LoadingState() {
  return (
    <div className="flex flex-col items-center justify-center py-20 px-4 animate-fade-in">
      <div className="relative mb-8">
        <div className="absolute inset-0 flex items-center justify-center">
          <div className="w-20 h-20 border-4 border-primary-200 dark:border-primary-800 border-t-primary-600 dark:border-t-primary-400 rounded-full animate-spin"></div>
        </div>
        <Sparkles className="w-12 h-12 text-primary-600 dark:text-primary-400 animate-pulse" />
      </div>
      <h3 className="text-2xl font-semibold text-gray-900 dark:text-white mb-2">
        AI is generating your execution plan...
      </h3>
      <p className="text-gray-600 dark:text-gray-400 text-center max-w-md">
        Our AI is analyzing your issue and creating a comprehensive, structured plan
        tailored to your specific needs.
      </p>
      
      {/* Skeleton loader */}
      <div className="mt-12 w-full max-w-2xl space-y-4">
        <div className="h-8 bg-gray-200 dark:bg-gray-700 rounded-lg animate-pulse"></div>
        <div className="h-4 bg-gray-200 dark:bg-gray-700 rounded-lg animate-pulse w-3/4"></div>
        <div className="h-4 bg-gray-200 dark:bg-gray-700 rounded-lg animate-pulse w-5/6"></div>
        <div className="h-32 bg-gray-200 dark:bg-gray-700 rounded-lg animate-pulse mt-6"></div>
      </div>
    </div>
  );
}
