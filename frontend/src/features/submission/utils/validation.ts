/**
 * Client-side validation for submission form
 */
import { SubmissionData } from '../../../types';

export interface ValidationErrors {
  [field: string]: string;
}

export const validateSubmission = (
  data: SubmissionData
): ValidationErrors => {
  const errors: ValidationErrors = {};

  // Date validation
  if (!data.date) {
    errors.date = 'Date is required';
  }

  // First name validation
  if (!data.first_name) {
    errors.first_name = 'First name is required';
  } else if (data.first_name.includes(' ')) {
    errors.first_name = 'No whitespace in first name is allowed';
  }

  // Last name validation
  if (!data.last_name) {
    errors.last_name = 'Last name is required';
  } else if (data.last_name.includes(' ')) {
    errors.last_name = 'No whitespace in last name is allowed';
  }

  return errors;
};
