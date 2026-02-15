import type { GenerateRequest, GenerateResponse, ApiError } from '../types';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export async function sendMessage(
  issueText: string
): Promise<GenerateResponse> {
  try {
    // Convert natural language to structured request
    const request: GenerateRequest = {
      description: issueText,
    };

    const response = await fetch(`${API_URL}/generate`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(request),
    });

    if (!response.ok) {
      const error: ApiError = {
        message: `HTTP error! status: ${response.status}`,
        status: response.status,
      };
      throw error;
    }

    const data: GenerateResponse = await response.json();
    
    // Validate response has answer field
    if (!data) {
      throw new Error('Invalid response from server');
    }
    
    // Ensure answer is a string
    if (typeof data.answer !== 'string' || !data.answer.trim()) {
      // Try to extract answer from response if it exists elsewhere
      if (data && typeof data === 'object') {
        const anyData = data as any;
        if (anyData.output && typeof anyData.output === 'string') {
          data.answer = anyData.output;
        } else if (anyData.response && typeof anyData.response === 'string') {
          data.answer = anyData.response;
        } else {
          throw new Error('Invalid response format from server');
        }
      } else {
        throw new Error('Invalid response format from server');
      }
    }
    
    return data;
  } catch (error) {
    if (error instanceof TypeError && error.message.includes('fetch')) {
      const apiError: ApiError = {
        message: 'Failed to connect to API. Make sure the server is running.',
      };
      throw apiError;
    }
    // Re-throw with user-friendly message
    if (error instanceof Error) {
      throw new Error('Something went wrong. Please try again.');
    }
    throw error;
  }
}

export async function healthCheck(): Promise<boolean> {
  try {
    const response = await fetch(`${API_URL}/`);
    return response.ok;
  } catch {
    return false;
  }
}
