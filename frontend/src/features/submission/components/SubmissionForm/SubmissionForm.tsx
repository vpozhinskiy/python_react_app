import React, { ChangeEvent, FormEvent } from 'react';
import Input from '../../../../components/form/Input';
import Button from '../../../../components/common/Button';
import Spinner from '../../../../components/common/Spinner';
import { SubmissionData } from '../../../../types';
import { ValidationErrors } from '../../utils/validation';
import styles from './SubmissionForm.module.css';

interface SubmissionFormProps {
  formData: SubmissionData;
  errors: ValidationErrors;
  loading: boolean;
  onChange: (e: ChangeEvent<HTMLInputElement>) => void;
  onSubmit: (e: FormEvent<HTMLFormElement>) => void;
}

const SubmissionForm: React.FC<SubmissionFormProps> = ({
  formData,
  errors,
  loading,
  onChange,
  onSubmit,
}) => {
  return (
    <form onSubmit={onSubmit} className={styles.form}>
      <Input
        label="Date"
        name="date"
        type="date"
        value={formData.date}
        onChange={onChange}
        error={errors.date}
        required
      />

      <Input
        label="First Name"
        name="first_name"
        type="text"
        value={formData.first_name}
        onChange={onChange}
        error={errors.first_name}
        required
        placeholder="Enter first name (no spaces)"
      />

      <Input
        label="Last Name"
        name="last_name"
        type="text"
        value={formData.last_name}
        onChange={onChange}
        error={errors.last_name}
        required
        placeholder="Enter last name (no spaces)"
      />

      <Button type="submit" disabled={loading}>
        {loading ? 'Submitting...' : 'Submit'}
      </Button>

      {loading && <Spinner text="Submitting your data..." />}
    </form>
  );
};

export default SubmissionForm;
