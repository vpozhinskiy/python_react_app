import React from 'react';
import Link from '../../../../components/common/Link';
import Button from '../../../../components/common/Button';
import styles from './SubmissionSuccess.module.css';

interface SubmissionSuccessProps {
  onReset: () => void;
}

const SubmissionSuccess: React.FC<SubmissionSuccessProps> = ({ onReset }) => {
  return (
    <div className={styles.container}>
      <div className={styles.success}>
        <h2 className={styles.title}>✓ Success!</h2>
        <p className={styles.message}>Your data has been saved successfully.</p>

        <div className={styles.actions}>
          <Link to="/history" className={styles.link}>
            Go to History Page (Page 3)
          </Link>
          <Button onClick={onReset} variant="secondary">
            Submit Another
          </Button>
        </div>
      </div>
    </div>
  );
};

export default SubmissionSuccess;
