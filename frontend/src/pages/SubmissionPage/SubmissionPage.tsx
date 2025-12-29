import React from 'react';
import Link from '../../components/common/Link';
import useSubmissionForm from '../../features/submission/hooks/useSubmissionForm';
import SubmissionForm from '../../features/submission/components/SubmissionForm';
import SubmissionSuccess from '../../features/submission/components/SubmissionSuccess';
import styles from './SubmissionPage.module.css';

const SubmissionPage: React.FC = () => {
  const { formData, errors, loading, success, handleChange, handleSubmit, reset } =
    useSubmissionForm();

  if (success) {
    return (
      <div className={styles.container}>
        <SubmissionSuccess onReset={reset} />
        <Link to="/" className={styles.backLink}>
          ← Back to Home
        </Link>
      </div>
    );
  }

  return (
    <div className={styles.container}>
      <h1 className={styles.title}>Submit Form</h1>
      <p className={styles.description}>
        Fill out the form below to submit your data. No whitespace is allowed in
        name fields.
      </p>

      <SubmissionForm
        formData={formData}
        errors={errors}
        loading={loading}
        onChange={handleChange}
        onSubmit={handleSubmit}
      />

      <Link to="/" className={styles.backLink}>
        ← Back to Home
      </Link>
    </div>
  );
};

export default SubmissionPage;
