export interface GenerateRequest {
  title?: string;
  description: string;
  team_size?: number;
  timeframe_weeks?: number;
  constraints?: string;
}

export interface GenerateResponse {
  answer: string;
  metadata?: {
    model_used?: string;
    generation_time?: string;
  };
}

export interface ExecutionPlan {
  title?: string;
  elevator_pitch?: string;
  goals?: string[];
  milestones?: Milestone[];
  roles?: Role[];
  tech_stack?: string[];
  risks?: Risk[];
  success_criteria?: string[];
  est_hours?: number;
}

export interface Milestone {
  name: string;
  duration_days: number;
  tasks: string[];
  deliverable: string;
}

export interface Role {
  role: string;
  skills: string[];
  time_commitment_hours: number;
}

export interface Risk {
  risk: string;
  probability: "low" | "medium" | "high";
  mitigation: string;
}

export interface ExplainabilityItem {
  example_id: number;
  similarity: number;
  input: string;
  output_summary: string;
}

export interface ApiError {
  message: string;
  status?: number;
}

export interface ChatMessage {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: Date;
}

export interface ChatHistory {
  id: string;
  title: string;
  messages: ChatMessage[];
  createdAt: Date;
  updatedAt: Date;
}
