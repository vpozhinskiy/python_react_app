import React from 'react';
import styles from './TotalCount.module.css';

interface TotalCountProps {
  total: number;
}

const TotalCount: React.FC<TotalCountProps> = ({ total }) => {
  return (
    <p className={styles.total}>
      Total records: <strong>{total}</strong>
    </p>
  );
};

export default TotalCount;
