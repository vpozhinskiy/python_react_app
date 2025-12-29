/**
 * TypeScript type definitions for component props
 */
import { ReactNode, ChangeEvent, FormEvent } from 'react';

// Common component props
export interface ButtonProps {
  children: ReactNode;
  onClick?: () => void;
  type?: 'button' | 'submit' | 'reset';
  disabled?: boolean;
  variant?: 'primary' | 'secondary';
  className?: string;
}

export interface SpinnerProps {
  size?: 'small' | 'medium' | 'large';
  text?: string;
}

export interface ErrorMessageProps {
  message: string | null;
  onRetry?: () => void;
}

export interface LinkProps {
  to: string;
  children: ReactNode;
  className?: string;
}

// Form component props
export interface InputProps {
  label: string;
  name: string;
  type?: 'text' | 'date' | 'email' | 'number';
  value: string;
  onChange: (e: ChangeEvent<HTMLInputElement>) => void;
  error?: string | string[] | null;
  required?: boolean;
  placeholder?: string;
  disabled?: boolean;
}

export interface SelectProps {
  label: string;
  name: string;
  value: string;
  onChange: (e: ChangeEvent<HTMLSelectElement>) => void;
  options: Array<{ value: string; label: string }>;
  error?: string | string[] | null;
  required?: boolean;
  placeholder?: string;
  disabled?: boolean;
}

export interface FieldErrorProps {
  name: string;
  error?: string | string[] | null;
}

// Table component props
export interface TableColumn<T> {
  key: keyof T | string;
  header: string;
  render?: (item: T) => ReactNode;
}

export interface TableProps<T> {
  columns: TableColumn<T>[];
  data: T[];
  keyExtractor: (item: T) => string | number;
}
