import React, { useState, ChangeEvent, FormEvent } from 'react';
import Input from '../../../../components/form/Input';
import Select from '../../../../components/form/Select';
import Button from '../../../../components/common/Button';
import { HistoryFilter as FilterType, FilterOptions } from '../../../../types';
import styles from './HistoryFilter.module.css';

interface HistoryFilterProps {
  filters: FilterType;
  uniqueNames: FilterOptions;
  onSubmit: (filters: FilterType) => void;
}

const HistoryFilter: React.FC<HistoryFilterProps> = ({
  filters: initialFilters,
  uniqueNames,
  onSubmit,
}) => {
  const [filters, setFilters] = useState<FilterType>(initialFilters);

  React.useEffect(() => {
    setFilters(initialFilters);
  }, [initialFilters]);

  const handleChange = (
    e: ChangeEvent<HTMLInputElement | HTMLSelectElement>
  ) => {
    const { name, value } = e.target;
    setFilters((prev) => ({ ...prev, [name]: value || undefined }));
  };

  const handleSubmit = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    onSubmit(filters);
  };

  return (
    <form onSubmit={handleSubmit} className={styles.form}>
      <div className={styles.fields}>
        <Input
          label="Date"
          name="date"
          type="date"
          value={filters.date}
          onChange={handleChange}
          required
        />

        <Select
          label="First Name"
          name="first_name"
          value={filters.first_name || ''}
          onChange={handleChange}
          options={uniqueNames.first_names.map((name) => ({
            value: name,
            label: name,
          }))}
          placeholder="All (optional)"
        />

        <Select
          label="Last Name"
          name="last_name"
          value={filters.last_name || ''}
          onChange={handleChange}
          options={uniqueNames.last_names.map((name) => ({
            value: name,
            label: name,
          }))}
          placeholder="All (optional)"
        />
      </div>

      <Button type="submit">Show</Button>
    </form>
  );
};

export default HistoryFilter;
