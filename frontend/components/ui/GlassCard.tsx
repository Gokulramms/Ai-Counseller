'use client';

import React from 'react';
import '../styles/glassmorphism.css';

interface GlassCardProps {
    children: React.ReactNode;
    className?: string;
    glow?: boolean;
    onClick?: () => void;
}

export default function GlassCard({ children, className = '', glow = false, onClick }: GlassCardProps) {
    const baseClass = glow ? 'glass-card-glow' : 'glass-card';

    return (
        <div
            className={`${baseClass} ${className}`}
            onClick={onClick}
            style={{ cursor: onClick ? 'pointer' : 'default' }}
        >
            {children}
        </div>
    );
}
