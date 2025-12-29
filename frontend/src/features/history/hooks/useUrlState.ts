/**
 * Hook to sync filter state with URL query parameters
 * Enables browser back/forward and shareable URLs
 */
import { useEffect, useState } from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import { HistoryFilter } from '../../../types';

interface UseUrlStateResult {
  filters: HistoryFilter;
  updateFilters: (newFilters: HistoryFilter) => void;
}

const useUrlState = (): UseUrlStateResult => {
  const location = useLocation();
  const navigate = useNavigate();
  const parseSearchParams = (search: string): HistoryFilter => {
    const params = new URLSearchParams(search);
    return {
      date: params.get('date') || '',
      first_name: params.get('first_name') || undefined,
      last_name: params.get('last_name') || undefined,
    };
  };

  const [filters, setFilters] = useState<HistoryFilter>(() =>
    parseSearchParams(location.search)
  );

  // Sync filters when location changes (back/forward navigation)
  useEffect(() => {
    setFilters(parseSearchParams(location.search));
  }, [location.search]);

  // Update URL when filters change
  const updateFilters = (newFilters: HistoryFilter) => {
    setFilters(newFilters);

    const params = new URLSearchParams();
    if (newFilters.date) params.set('date', newFilters.date);
    if (newFilters.first_name) params.set('first_name', newFilters.first_name);
    if (newFilters.last_name) params.set('last_name', newFilters.last_name);

    navigate(`?${params.toString()}`, { replace: true });
  };

  return { filters, updateFilters };
};

export default useUrlState;
