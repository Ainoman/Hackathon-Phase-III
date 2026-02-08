// Type definitions for the Todo Application

// Task interface
export interface Task {
  id: number;
  user_id: string; // UUID string
  title: string;
  description?: string;
  completed: boolean;
  created_at: string; // ISO date string
  updated_at: string; // ISO date string
}

// Task creation data (without ID and timestamps)
export interface TaskCreateData {
  title: string;
  description?: string;
  completed?: boolean;
}

// Task update data (all fields optional)
export interface TaskUpdateData {
  title?: string;
  description?: string;
  completed?: boolean;
}

// User interface
export interface User {
  id: string; // UUID string
  email: string;
  email_verified: boolean;
  name?: string;
  image?: string;
  created_at: string; // ISO date string
  updated_at: string; // ISO date string
}

// Authentication state
export interface AuthState {
  user: User | null;
  loading: boolean;
  error: string | null;
}

// Task filter options
export type TaskFilter = 'all' | 'active' | 'completed';

// API response types
export interface ApiResponse<T> {
  data: T;
  success: boolean;
  message?: string;
}

export interface ApiError {
  detail: string;
}