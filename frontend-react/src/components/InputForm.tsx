import { useState, FormEvent } from 'react';
import { Send, FileText, Users, Clock, AlertCircle } from 'lucide-react';
import type { GenerateRequest } from '../types';

interface InputFormProps {
  onSubmit: (data: GenerateRequest) => void;
  isLoading: boolean;
}

export function InputForm({ onSubmit, isLoading }: InputFormProps) {
  const [formData, setFormData] = useState<GenerateRequest>({
    title: '',
    description: '',
    team_size: undefined,
    timeframe_weeks: undefined,
    constraints: '',
  });

  const [errors, setErrors] = useState<Partial<Record<keyof GenerateRequest, string>>>({});

  const handleChange = (field: keyof GenerateRequest, value: string | number | undefined) => {
    setFormData((prev) => ({ ...prev, [field]: value }));
    // Clear error when user starts typing
    if (errors[field]) {
      setErrors((prev) => ({ ...prev, [field]: undefined }));
    }
  };

  const validate = (): boolean => {
    const newErrors: Partial<Record<keyof GenerateRequest, string>> = {};

    if (!formData.description.trim()) {
      newErrors.description = 'Description is required';
    }

    if (formData.team_size !== undefined && formData.team_size < 1) {
      newErrors.team_size = 'Team size must be at least 1';
    }

    if (formData.timeframe_weeks !== undefined && formData.timeframe_weeks < 1) {
      newErrors.timeframe_weeks = 'Timeframe must be at least 1 week';
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault();
    if (validate()) {
      onSubmit(formData);
    }
  };

  const handleReset = () => {
    setFormData({
      title: '',
      description: '',
      team_size: undefined,
      timeframe_weeks: undefined,
      constraints: '',
    });
    setErrors({});
  };

  return (
    <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <div className="max-w-3xl mx-auto">
        <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-xl border border-gray-200 dark:border-gray-700 p-8 sm:p-10">
          <div className="mb-8">
            <h2 className="text-3xl font-bold text-gray-900 dark:text-white mb-2">
              Describe Your Issue
            </h2>
            <p className="text-gray-600 dark:text-gray-400">
              Provide details about the campus bureaucracy issue you need help with.
            </p>
          </div>

          <form onSubmit={handleSubmit} className="space-y-6">
            {/* Title */}
            <div>
              <label
                htmlFor="title"
                className="flex items-center space-x-2 text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2"
              >
                <FileText className="w-4 h-4" />
                <span>Issue Title (Optional)</span>
              </label>
              <input
                type="text"
                id="title"
                value={formData.title}
                onChange={(e) => handleChange('title', e.target.value)}
                placeholder="e.g., Lost Student ID"
                className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg bg-white dark:bg-gray-700 text-gray-900 dark:text-white placeholder-gray-400 dark:placeholder-gray-500 focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all duration-200"
              />
            </div>

            {/* Description */}
            <div>
              <label
                htmlFor="description"
                className="flex items-center space-x-2 text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2"
              >
                <FileText className="w-4 h-4" />
                <span>Description *</span>
              </label>
              <textarea
                id="description"
                value={formData.description}
                onChange={(e) => handleChange('description', e.target.value)}
                placeholder="I lost my student ID two days before final exams; I need to sit for the exam tomorrow but don't have the card."
                rows={5}
                required
                className={`w-full px-4 py-3 border rounded-lg bg-white dark:bg-gray-700 text-gray-900 dark:text-white placeholder-gray-400 dark:placeholder-gray-500 focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all duration-200 resize-none ${
                  errors.description
                    ? 'border-red-300 dark:border-red-600'
                    : 'border-gray-300 dark:border-gray-600'
                }`}
              />
              {errors.description && (
                <p className="mt-1 text-sm text-red-600 dark:text-red-400 flex items-center space-x-1">
                  <AlertCircle className="w-4 h-4" />
                  <span>{errors.description}</span>
                </p>
              )}
              <p className="mt-1 text-xs text-gray-500 dark:text-gray-400">
                Provide 1-5 sentences describing the issue
              </p>
            </div>

            {/* Team Size and Timeframe */}
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
              <div>
                <label
                  htmlFor="team_size"
                  className="flex items-center space-x-2 text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2"
                >
                  <Users className="w-4 h-4" />
                  <span>Team Size (Optional)</span>
                </label>
                <input
                  type="number"
                  id="team_size"
                  value={formData.team_size || ''}
                  onChange={(e) =>
                    handleChange('team_size', e.target.value ? parseInt(e.target.value) : undefined)
                  }
                  min="1"
                  max="20"
                  placeholder="e.g., 3"
                  className={`w-full px-4 py-3 border rounded-lg bg-white dark:bg-gray-700 text-gray-900 dark:text-white placeholder-gray-400 dark:placeholder-gray-500 focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all duration-200 ${
                    errors.team_size
                      ? 'border-red-300 dark:border-red-600'
                      : 'border-gray-300 dark:border-gray-600'
                  }`}
                />
                {errors.team_size && (
                  <p className="mt-1 text-sm text-red-600 dark:text-red-400 flex items-center space-x-1">
                    <AlertCircle className="w-4 h-4" />
                    <span>{errors.team_size}</span>
                  </p>
                )}
              </div>

              <div>
                <label
                  htmlFor="timeframe_weeks"
                  className="flex items-center space-x-2 text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2"
                >
                  <Clock className="w-4 h-4" />
                  <span>Timeframe (Weeks, Optional)</span>
                </label>
                <input
                  type="number"
                  id="timeframe_weeks"
                  value={formData.timeframe_weeks || ''}
                  onChange={(e) =>
                    handleChange('timeframe_weeks', e.target.value ? parseInt(e.target.value) : undefined)
                  }
                  min="1"
                  max="52"
                  placeholder="e.g., 2"
                  className={`w-full px-4 py-3 border rounded-lg bg-white dark:bg-gray-700 text-gray-900 dark:text-white placeholder-gray-400 dark:placeholder-gray-500 focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all duration-200 ${
                    errors.timeframe_weeks
                      ? 'border-red-300 dark:border-red-600'
                      : 'border-gray-300 dark:border-gray-600'
                  }`}
                />
                {errors.timeframe_weeks && (
                  <p className="mt-1 text-sm text-red-600 dark:text-red-400 flex items-center space-x-1">
                    <AlertCircle className="w-4 h-4" />
                    <span>{errors.timeframe_weeks}</span>
                  </p>
                )}
              </div>
            </div>

            {/* Constraints */}
            <div>
              <label
                htmlFor="constraints"
                className="flex items-center space-x-2 text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2"
              >
                <AlertCircle className="w-4 h-4" />
                <span>Constraints (Optional)</span>
              </label>
              <input
                type="text"
                id="constraints"
                value={formData.constraints}
                onChange={(e) => handleChange('constraints', e.target.value)}
                placeholder="e.g., No internet access, offline only"
                className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg bg-white dark:bg-gray-700 text-gray-900 dark:text-white placeholder-gray-400 dark:placeholder-gray-500 focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all duration-200"
              />
              <p className="mt-1 text-xs text-gray-500 dark:text-gray-400">
                Any special constraints or requirements
              </p>
            </div>

            {/* Buttons */}
            <div className="flex flex-col sm:flex-row gap-4 pt-4">
              <button
                type="submit"
                disabled={isLoading}
                className="flex-1 px-6 py-3 bg-primary-600 hover:bg-primary-700 disabled:bg-gray-400 disabled:cursor-not-allowed text-white font-semibold rounded-lg shadow-lg hover:shadow-xl transform hover:-translate-y-0.5 transition-all duration-200 flex items-center justify-center space-x-2"
              >
                {isLoading ? (
                  <>
                    <div className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
                    <span>Generating...</span>
                  </>
                ) : (
                  <>
                    <Send className="w-5 h-5" />
                    <span>Generate Plan</span>
                  </>
                )}
              </button>
              <button
                type="button"
                onClick={handleReset}
                disabled={isLoading}
                className="px-6 py-3 border border-gray-300 dark:border-gray-600 text-gray-700 dark:text-gray-300 font-medium rounded-lg hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors duration-200"
              >
                Reset
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  );
}
