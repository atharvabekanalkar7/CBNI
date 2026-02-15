import { GraduationCap } from 'lucide-react';
import { DarkModeToggle } from './DarkModeToggle';

export function Header() {
  return (
    <header className="sticky top-0 z-50 w-full border-b border-gray-200 dark:border-gray-800 bg-white/80 dark:bg-gray-900/80 backdrop-blur-sm">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          <div className="flex items-center space-x-3">
            <GraduationCap className="w-8 h-8 text-primary-600 dark:text-primary-400" />
            <div>
              <h1 className="text-xl font-bold text-gray-900 dark:text-white">
                CBNI
              </h1>
              <p className="text-xs text-gray-500 dark:text-gray-400">
                Campus Bureaucracy Navigation
              </p>
            </div>
          </div>
          <DarkModeToggle />
        </div>
      </div>
    </header>
  );
}
