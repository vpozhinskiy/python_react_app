import React from 'react';
import { SpinnerProps } from '../../../types';
import styles from './Spinner.module.css';

const Spinner: React.FC<SpinnerProps> = ({
  size = 'medium',
  text = 'Loading...'
}) => {
  return (
    <div className={styles.container} role="status" aria-live="polite">
      <div className={`${styles.spinner} ${styles[size]}`} />
      {text && <p className={styles.text}>{text}</p>}
    </div>
  );
};

export default Spinner;
