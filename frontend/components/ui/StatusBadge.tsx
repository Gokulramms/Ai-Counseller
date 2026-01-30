'use client';

import React from 'react';
import '../styles/glassmorphism.css';

type BadgeVariant = 'success' | 'warning' | 'danger' | 'primary';

interface StatusBadgeProps {
    children: React.ReactNode;
    variant: BadgeVariant;
    className?: string;
    icon?: React.ReactNode;
}

export default function StatusBadge({ children, variant, className = '', icon }: StatusBadgeProps) {
    const variantClass = `badge-${variant}`;

    return (
        <span className={`badge ${variantClass} ${className}`}>
            {icon && <span className="mr-1">{icon}</span>}
            {children}
        </span>
    );
}
