import React from 'react';
import { FieldErrorProps } from '../../../types';
import styles from './FieldError.module.css';

const FieldError: React.FC<FieldErrorProps> = ({ name, error }) => {
  if (!error) return null;

  // Error can be a string or array of strings
  const errorMessage = Array.isArray(error) ? error[0] : error;

  return (
    <span id={`${name}-error`} className={styles.error} role="alert">
      {errorMessage}
    </span>
  );
};

export default FieldError;
