import React from 'react';
import Link from '../../components/common/Link';
import styles from './HomePage.module.css';

const HomePage: React.FC = () => {
  return (
    <div className={styles.container}>
      <h1 className={styles.title}>Welcome to Submission App</h1>
      <p className={styles.description}>
        Navigate to the pages below to submit forms or view submission history.
      </p>

      <nav className={styles.navigation}>
        <Link to="/submission" className={styles.link}>
          Go to Submission Form (Page 2) →
        </Link>
        <Link to="/history" className={styles.link}>
          Go to History (Page 3) →
        </Link>
      </nav>
    </div>
  );
};

export default HomePage;
