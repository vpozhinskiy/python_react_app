import React from 'react';
import { TableProps } from '../../../types';
import styles from './Table.module.css';

function Table<T>({
  columns,
  data,
  keyExtractor,
}: TableProps<T>): React.JSX.Element {
  return (
    <div className={styles.tableContainer}>
      <table className={styles.table}>
        <thead>
          <tr>
            {columns.map((column) => (
              <th key={String(column.key)} className={styles.th}>
                {column.header}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {data.map((item) => (
            <tr key={keyExtractor(item)} className={styles.tr}>
              {columns.map((column) => (
                <td key={String(column.key)} className={styles.td}>
                  {column.render
                    ? column.render(item)
                    : String(item[column.key as keyof T])}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default Table;
