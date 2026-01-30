'use client';

import React from 'react';
import '../styles/glassmorphism.css';

interface AnimatedButtonProps {
    children: React.ReactNode;
    onClick?: () => void;
    variant?: 'primary' | 'glass';
    className?: string;
    disabled?: boolean;
    type?: 'button' | 'submit' | 'reset';
}

export default function AnimatedButton({
    children,
    onClick,
    variant = 'primary',
    className = '',
    disabled = false,
    type = 'button'
}: AnimatedButtonProps) {
    const variantClass = variant === 'primary' ? 'btn-primary' : 'btn-glass';

    return (
        <button
            type={type}
            className={`btn ${variantClass} ${className}`}
            onClick={onClick}
            disabled={disabled}
        >
            {children}
        </button>
    );
}
