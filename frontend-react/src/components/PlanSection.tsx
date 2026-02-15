import { Target, Users, AlertTriangle, CheckCircle2, Code, Clock, TrendingUp } from 'lucide-react';
import type { ExecutionPlan, Role, Risk } from '../types';
import { Timeline } from './Timeline';

interface PlanSectionProps {
  plan: ExecutionPlan;
}

export function PlanSection({ plan }: PlanSectionProps) {
  return (
    <div className="space-y-8 animate-fade-in">
      {/* Title and Elevator Pitch */}
      <div className="bg-gradient-to-r from-primary-50 to-purple-50 dark:from-gray-800 dark:to-gray-900 rounded-2xl p-8 border border-primary-100 dark:border-gray-700">
        <h2 className="text-3xl font-bold text-gray-900 dark:text-white mb-4">
          {plan.title}
        </h2>
        <p className="text-lg text-gray-700 dark:text-gray-300 leading-relaxed">
          {plan.elevator_pitch}
        </p>
      </div>

      {/* Goals */}
      <section className="bg-white dark:bg-gray-800 rounded-xl border border-gray-200 dark:border-gray-700 p-6 shadow-sm">
        <div className="flex items-center space-x-3 mb-4">
          <Target className="w-6 h-6 text-primary-600 dark:text-primary-400" />
          <h3 className="text-xl font-semibold text-gray-900 dark:text-white">Goals</h3>
        </div>
        <ul className="space-y-3">
          {plan.goals.map((goal, index) => (
            <li key={index} className="flex items-start space-x-3">
              <div className="flex-shrink-0 w-6 h-6 rounded-full bg-primary-100 dark:bg-primary-900 flex items-center justify-center mt-0.5">
                <span className="text-xs font-semibold text-primary-600 dark:text-primary-400">
                  {index + 1}
                </span>
              </div>
              <span className="text-gray-700 dark:text-gray-300 flex-1">{goal}</span>
            </li>
          ))}
        </ul>
      </section>

      {/* Milestones Timeline */}
      <section className="bg-white dark:bg-gray-800 rounded-xl border border-gray-200 dark:border-gray-700 p-6 shadow-sm">
        <div className="flex items-center space-x-3 mb-6">
          <TrendingUp className="w-6 h-6 text-primary-600 dark:text-primary-400" />
          <h3 className="text-xl font-semibold text-gray-900 dark:text-white">Milestones</h3>
        </div>
        <Timeline milestones={plan.milestones} />
      </section>

      {/* Roles */}
      <section className="bg-white dark:bg-gray-800 rounded-xl border border-gray-200 dark:border-gray-700 p-6 shadow-sm">
        <div className="flex items-center space-x-3 mb-4">
          <Users className="w-6 h-6 text-primary-600 dark:text-primary-400" />
          <h3 className="text-xl font-semibold text-gray-900 dark:text-white">Roles & Responsibilities</h3>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {plan.roles.map((role, index) => (
            <div
              key={index}
              className="bg-gray-50 dark:bg-gray-700/50 rounded-lg p-4 border border-gray-200 dark:border-gray-600 hover:shadow-md transition-shadow duration-200"
            >
              <div className="flex items-start justify-between mb-2">
                <h4 className="font-semibold text-gray-900 dark:text-white">{role.role}</h4>
                <div className="flex items-center space-x-1 text-sm text-gray-600 dark:text-gray-400">
                  <Clock className="w-4 h-4" />
                  <span>{role.time_commitment_hours}h</span>
                </div>
              </div>
              <div className="flex flex-wrap gap-2 mt-2">
                {role.skills.map((skill, skillIndex) => (
                  <span
                    key={skillIndex}
                    className="text-xs px-2 py-1 bg-primary-100 dark:bg-primary-900 text-primary-700 dark:text-primary-300 rounded-full"
                  >
                    {skill}
                  </span>
                ))}
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Tech Stack */}
      <section className="bg-white dark:bg-gray-800 rounded-xl border border-gray-200 dark:border-gray-700 p-6 shadow-sm">
        <div className="flex items-center space-x-3 mb-4">
          <Code className="w-6 h-6 text-primary-600 dark:text-primary-400" />
          <h3 className="text-xl font-semibold text-gray-900 dark:text-white">Tech Stack</h3>
        </div>
        <div className="flex flex-wrap gap-2">
          {plan.tech_stack.map((tech, index) => (
            <span
              key={index}
              className="px-4 py-2 bg-gray-100 dark:bg-gray-700 text-gray-700 dark:text-gray-300 rounded-lg text-sm font-medium"
            >
              {tech}
            </span>
          ))}
        </div>
      </section>

      {/* Risks */}
      <section className="bg-white dark:bg-gray-800 rounded-xl border border-gray-200 dark:border-gray-700 p-6 shadow-sm">
        <div className="flex items-center space-x-3 mb-4">
          <AlertTriangle className="w-6 h-6 text-amber-600 dark:text-amber-400" />
          <h3 className="text-xl font-semibold text-gray-900 dark:text-white">Risks & Mitigation</h3>
        </div>
        <div className="space-y-4">
          {plan.risks.map((risk, index) => (
            <div
              key={index}
              className="bg-amber-50 dark:bg-amber-900/20 border border-amber-200 dark:border-amber-800 rounded-lg p-4"
            >
              <div className="flex items-start justify-between mb-2">
                <h4 className="font-semibold text-gray-900 dark:text-white">{risk.risk}</h4>
                <span
                  className={`px-3 py-1 rounded-full text-xs font-semibold ${
                    risk.probability === 'high'
                      ? 'bg-red-100 dark:bg-red-900 text-red-700 dark:text-red-300'
                      : risk.probability === 'medium'
                      ? 'bg-yellow-100 dark:bg-yellow-900 text-yellow-700 dark:text-yellow-300'
                      : 'bg-green-100 dark:bg-green-900 text-green-700 dark:text-green-300'
                  }`}
                >
                  {risk.probability}
                </span>
              </div>
              <p className="text-sm text-gray-700 dark:text-gray-300">
                <span className="font-medium">Mitigation:</span> {risk.mitigation}
              </p>
            </div>
          ))}
        </div>
      </section>

      {/* Success Criteria */}
      <section className="bg-white dark:bg-gray-800 rounded-xl border border-gray-200 dark:border-gray-700 p-6 shadow-sm">
        <div className="flex items-center space-x-3 mb-4">
          <CheckCircle2 className="w-6 h-6 text-green-600 dark:text-green-400" />
          <h3 className="text-xl font-semibold text-gray-900 dark:text-white">Success Criteria</h3>
        </div>
        <ul className="space-y-3">
          {plan.success_criteria.map((criterion, index) => (
            <li key={index} className="flex items-start space-x-3">
              <CheckCircle2 className="w-5 h-5 text-green-600 dark:text-green-400 flex-shrink-0 mt-0.5" />
              <span className="text-gray-700 dark:text-gray-300">{criterion}</span>
            </li>
          ))}
        </ul>
      </section>

      {/* Estimated Hours */}
      <div className="bg-gradient-to-r from-primary-600 to-purple-600 dark:from-primary-700 dark:to-purple-700 rounded-xl p-6 text-white shadow-lg">
        <div className="flex items-center justify-between">
          <div>
            <p className="text-primary-100 dark:text-primary-200 text-sm font-medium mb-1">
              Estimated Total Time
            </p>
            <p className="text-3xl font-bold">{plan.est_hours} hours</p>
          </div>
          <Clock className="w-12 h-12 text-white/80" />
        </div>
      </div>
    </div>
  );
}

