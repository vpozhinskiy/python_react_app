/**
 * Custom hook for submission form logic
 */
import { useState, ChangeEvent, FormEvent } from 'react';
import { submitForm } from '../../../api';
import useApi from '../../../hooks/useApi';
import { validateSubmission, ValidationErrors } from '../utils/validation';
import { SubmissionData } from '../../../types';

interface UseSubmissionFormResult {
  formData: SubmissionData;
  errors: ValidationErrors;
  loading: boolean;
  success: boolean;
  handleChange: (e: ChangeEvent<HTMLInputElement>) => void;
  handleSubmit: (e: FormEvent<HTMLFormElement>) => void;
  reset: () => void;
}

const useSubmissionForm = (): UseSubmissionFormResult => {
  const [formData, setFormData] = useState<SubmissionData>({
    date: '',
    first_name: '',
    last_name: '',
  });
  const [errors, setErrors] = useState<ValidationErrors>({});
  const [success, setSuccess] = useState<boolean>(false);

  const { loading, execute } = useApi(submitForm);

  const handleChange = (e: ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));

    // Clear error on change
    if (errors[name]) {
      setErrors((prev) => {
        const newErrors = { ...prev };
        delete newErrors[name];
        return newErrors;
      });
    }
  };

  const handleSubmit = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();

    // Client-side validation
    const validationErrors = validateSubmission(formData);
    if (Object.keys(validationErrors).length > 0) {
      setErrors(validationErrors);
      return;
    }

    try {
      const result = await execute(formData);

      if (result.success) {
        setSuccess(true);
        setErrors({});
      } else {
        // Server validation errors
        const serverErrors: ValidationErrors = {};
        Object.entries(result.error).forEach(([field, messages]) => {
          serverErrors[field] = messages[0];
        });
        setErrors(serverErrors);
      }
    } catch (err) {
      console.error('Submission error:', err);
    }
  };

  const reset = () => {
    setFormData({ date: '', first_name: '', last_name: '' });
    setErrors({});
    setSuccess(false);
  };

  return {
    formData,
    errors,
    loading,
    success,
    handleChange,
    handleSubmit,
    reset,
  };
};

export default useSubmissionForm;
