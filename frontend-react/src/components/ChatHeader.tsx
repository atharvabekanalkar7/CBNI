import { Menu, GraduationCap } from 'lucide-react';
import { DarkModeToggle } from './DarkModeToggle';

interface ChatHeaderProps {
  onToggleSidebar: () => void;
}

export function ChatHeader({ onToggleSidebar }: ChatHeaderProps) {
  return (
    <header className="sticky top-0 z-30 w-full border-b border-gray-200 dark:border-gray-800 bg-white/80 dark:bg-gray-900/80 backdrop-blur-sm">
      <div className="flex items-center justify-between h-14 px-4">
        <div className="flex items-center space-x-3">
          <button
            onClick={onToggleSidebar}
            className="lg:hidden p-2 hover:bg-gray-100 dark:hover:bg-gray-800 rounded-lg transition-colors"
          >
            <Menu className="w-5 h-5 text-gray-600 dark:text-gray-400" />
          </button>
          <GraduationCap className="w-6 h-6 text-primary-600 dark:text-primary-400" />
          <div>
            <h1 className="text-lg font-bold text-gray-900 dark:text-white">
              CBNI Assistant
            </h1>
            <p className="text-xs text-gray-500 dark:text-gray-400">
              Campus Bureaucracy Navigation
            </p>
          </div>
        </div>
        <DarkModeToggle />
      </div>
    </header>
  );
}

