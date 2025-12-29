import React from 'react';
import Table from '../../../../components/table/Table';
import { HistoryItem, TableColumn } from '../../../../types';

interface HistoryTableProps {
  data: HistoryItem[];
}

const HistoryTable: React.FC<HistoryTableProps> = ({ data }) => {
  const columns: TableColumn<HistoryItem>[] = [
    {
      key: 'date',
      header: 'Date',
    },
    {
      key: 'first_name',
      header: 'First Name',
    },
    {
      key: 'last_name',
      header: 'Last Name',
    },
    {
      key: 'count',
      header: 'Previous Count',
      render: (item) => item.count.toString(),
    },
  ];

  return (
    <Table
      columns={columns}
      data={data}
      keyExtractor={(item) => item.id.toString()}
    />
  );
};

export default HistoryTable;
