import { CheckCircle2, Clock } from 'lucide-react';
import type { Milestone } from '../types';

interface TimelineProps {
  milestones: Milestone[];
}

export function Timeline({ milestones }: TimelineProps) {
  return (
    <div className="relative">
      {/* Vertical line */}
      <div className="absolute left-4 top-0 bottom-0 w-0.5 bg-gray-200 dark:bg-gray-700"></div>

      <div className="space-y-8">
        {milestones.map((milestone, index) => (
          <div key={index} className="relative flex items-start space-x-4 animate-slide-up" style={{ animationDelay: `${index * 0.1}s` }}>
            {/* Icon */}
            <div className="relative z-10 flex-shrink-0">
              <div className="w-8 h-8 rounded-full bg-primary-600 dark:bg-primary-500 flex items-center justify-center shadow-lg">
                <CheckCircle2 className="w-5 h-5 text-white" />
              </div>
            </div>

            {/* Content */}
            <div className="flex-1 bg-white dark:bg-gray-800 rounded-xl border border-gray-200 dark:border-gray-700 p-6 shadow-sm hover:shadow-md transition-shadow duration-200">
              <div className="flex items-start justify-between mb-4">
                <h4 className="text-lg font-semibold text-gray-900 dark:text-white">
                  {milestone.name}
                </h4>
                <div className="flex items-center space-x-1 text-sm text-gray-500 dark:text-gray-400 bg-gray-100 dark:bg-gray-700 px-3 py-1 rounded-full">
                  <Clock className="w-4 h-4" />
                  <span>{milestone.duration_days} day{milestone.duration_days !== 1 ? 's' : ''}</span>
                </div>
              </div>

              {/* Tasks */}
              <ul className="space-y-2 mb-4">
                {milestone.tasks.map((task, taskIndex) => (
                  <li key={taskIndex} className="flex items-start space-x-2 text-gray-700 dark:text-gray-300">
                    <span className="text-primary-600 dark:text-primary-400 mt-1">•</span>
                    <span>{task}</span>
                  </li>
                ))}
              </ul>

              {/* Deliverable */}
              <div className="pt-4 border-t border-gray-200 dark:border-gray-700">
                <p className="text-sm text-gray-600 dark:text-gray-400">
                  <span className="font-semibold text-gray-900 dark:text-white">Deliverable:</span>{' '}
                  {milestone.deliverable}
                </p>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

