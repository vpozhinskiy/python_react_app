/**
 * Hook to fetch and manage history data
 */
import { getHistory } from '../../../api';
import useApi from '../../../hooks/useApi';
import { HistoryFilter, HistoryItem } from '../../../types';

interface UseHistoryDataResult {
  results: HistoryItem[];
  total: number;
  loading: boolean;
  error: string | null;
  fetchHistory: () => Promise<void>;
}

const useHistoryData = (filters: HistoryFilter): UseHistoryDataResult => {
  const { data, loading, error, execute } = useApi(getHistory);

  const fetchHistory = async () => {
    if (!filters.date) return;

    try {
      await execute(filters);
    } catch (err) {
      console.error('Failed to fetch history:', err);
    }
  };

  return {
    results: data?.results || [],
    total: data?.total || 0,
    loading,
    error,
    fetchHistory,
  };
};

export default useHistoryData;
