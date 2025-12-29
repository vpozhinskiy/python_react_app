/**
 * API endpoint functions with TypeScript
 */
import apiClient from './client';
import {
  SubmissionData,
  SubmissionResponse,
  HistoryFilter,
  HistoryResponse,
  FilterOptions,
} from '../types';

/**
 * Submit form data to the backend
 */
export const submitForm = async (
  data: SubmissionData
): Promise<SubmissionResponse> => {
  const response = await apiClient.post<SubmissionResponse>('/submit', data);
  return response.data;
};

/**
 * Get submission history with optional filters
 */
export const getHistory = async (
  filters: HistoryFilter
): Promise<HistoryResponse> => {
  const params = new URLSearchParams();

  params.append('date', filters.date);
  if (filters.first_name) {
    params.append('first_name', filters.first_name);
  }
  if (filters.last_name) {
    params.append('last_name', filters.last_name);
  }

  const response = await apiClient.get<HistoryResponse>(
    `/history?${params.toString()}`
  );
  return response.data;
};

/**
 * Get unique first and last names for filter dropdowns
 */
export const getUniqueNames = async (): Promise<FilterOptions> => {
  const response = await apiClient.get<FilterOptions>('/names');
  return response.data;
};
