/**
 * TypeScript type definitions for API requests and responses
 */

// Submission types
export interface SubmissionData {
  date: string; // YYYY-MM-DD format
  first_name: string;
  last_name: string;
}

export interface SubmissionSuccessResponse {
  success: true;
}

export interface SubmissionErrorResponse {
  success: false;
  error: {
    [field: string]: string[];
  };
}

export type SubmissionResponse = SubmissionSuccessResponse | SubmissionErrorResponse;

// History types
export interface HistoryItem {
  id: number;
  date: string;
  first_name: string;
  last_name: string;
  count: number;
}

export interface HistoryFilter {
  date: string;
  first_name?: string;
  last_name?: string;
}

export interface HistoryResponse {
  results: HistoryItem[];
  total: number;
}

// Filter options
export interface FilterOptions {
  first_names: string[];
  last_names: string[];
}
