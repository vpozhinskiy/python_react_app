import React, { useLayoutEffect, useState, useEffect } from 'react';
import Link from '../../components/common/Link';
import useUrlState from '../../features/history/hooks/useUrlState';
import useHistoryData from '../../features/history/hooks/useHistoryData';
import HistoryFilter from '../../features/history/components/HistoryFilter';
import HistoryTable from '../../features/history/components/HistoryTable';
import TotalCount from '../../features/history/components/TotalCount';
import Spinner from '../../components/common/Spinner';
import ErrorMessage from '../../components/common/ErrorMessage';
import { HistoryFilter as FilterType, FilterOptions } from '../../types';
import { getUniqueNames } from '../../api';
import styles from './HistoryPage.module.css';

const HistoryPage: React.FC = () => {
  const { filters, updateFilters } = useUrlState();
  const { results, total, loading, error, fetchHistory } = useHistoryData(filters);
  const [uniqueNames, setUniqueNames] = useState<FilterOptions>({
    first_names: [],
    last_names: [],
  });

  // Fetch unique names on mount
  useEffect(() => {
    getUniqueNames()
      .then(setUniqueNames)
      .catch((err) => console.error('Failed to fetch unique names:', err));
  }, []);

  // Auto-fetch whenever filters change
  useLayoutEffect(() => {
    if (filters.date) {
      fetchHistory();
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [filters.date, filters.first_name, filters.last_name]);

  const handleFilterSubmit = (newFilters: FilterType) => {
    updateFilters(newFilters);
  };

  return (
    <div className={styles.container}>
      <h1 className={styles.title}>Submission History</h1>
      <p className={styles.description}>
        Filter and view your submission history. Select a date to view records.
      </p>

      <HistoryFilter
        filters={filters}
        uniqueNames={uniqueNames}
        onSubmit={handleFilterSubmit}
      />

      {loading && <Spinner text="Loading history..." />}
      {error && <ErrorMessage message={error} onRetry={fetchHistory} />}

      {!loading && !error && results.length > 0 && (
        <>
          <HistoryTable data={results} />
          <TotalCount total={total} />
        </>
      )}

      {!loading && !error && results.length === 0 && filters.date && (
        <p className={styles.noResults}>
          No results found for the selected filters.
        </p>
      )}

      {!filters.date && !loading && (
        <p className={styles.hint}>Please select a date to view history.</p>
      )}

      <Link to="/" className={styles.backLink}>
        ← Back to Home
      </Link>
    </div>
  );
};

export default HistoryPage;
