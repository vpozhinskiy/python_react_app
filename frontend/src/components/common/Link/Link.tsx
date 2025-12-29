import React from 'react';
import { Link as RouterLink } from 'react-router-dom';
import { LinkProps } from '../../../types';
import styles from './Link.module.css';

const Link: React.FC<LinkProps> = ({ to, children, className = '' }) => {
  return (
    <RouterLink to={to} className={`${styles.link} ${className}`}>
      {children}
    </RouterLink>
  );
};

export default Link;
