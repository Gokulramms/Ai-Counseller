'use client';
import { useState } from 'react';
import { Eye, EyeOff } from 'lucide-react';

interface PasswordInputProps {
    value: string;
    onChange: (value: string) => void;
    placeholder?: string;
    showStrength?: boolean;
    required?: boolean;
}

export default function PasswordInput({
    value,
    onChange,
    placeholder = "Enter password",
    showStrength = false,
    required = false
}: PasswordInputProps) {
    const [showPassword, setShowPassword] = useState(false);

    const getPasswordStrength = (password: string) => {
        if (!password) return { strength: 0, label: '', color: '' };

        let strength = 0;
        if (password.length >= 8) strength++;
        if (/[a-z]/.test(password) && /[A-Z]/.test(password)) strength++;
        if (/\d/.test(password)) strength++;
        if (/[^a-zA-Z\d]/.test(password)) strength++;

        const labels = ['', 'Weak', 'Fair', 'Good', 'Strong'];
        const colors = ['', 'var(--error)', 'var(--warning)', 'var(--accent-cyan)', 'var(--success)'];

        return { strength, label: labels[strength], color: colors[strength] };
    };

    const passwordStrength = showStrength ? getPasswordStrength(value) : null;

    return (
        <div className="w-full">
            <div className="relative">
                <input
                    type={showPassword ? 'text' : 'password'}
                    value={value}
                    onChange={(e) => onChange(e.target.value)}
                    placeholder={placeholder}
                    required={required}
                    className="w-full px-4 py-3 pr-12 rounded-lg transition-all"
                    style={{
                        background: 'var(--bg-secondary)',
                        border: '1px solid rgba(255, 255, 255, 0.1)',
                        color: 'var(--text-primary)'
                    }}
                />
                <button
                    type="button"
                    onClick={() => setShowPassword(!showPassword)}
                    className="absolute right-3 top-1/2 -translate-y-1/2 p-2 rounded-lg transition-all hover:bg-white/10"
                    style={{ color: 'var(--text-muted)' }}
                >
                    {showPassword ? (
                        <EyeOff className="w-5 h-5" />
                    ) : (
                        <Eye className="w-5 h-5" />
                    )}
                </button>
            </div>

            {showStrength && value && passwordStrength && (
                <div className="mt-2">
                    <div className="flex gap-1 mb-1">
                        {[1, 2, 3, 4].map((level) => (
                            <div
                                key={level}
                                className="h-1 flex-1 rounded-full transition-all"
                                style={{
                                    background: level <= passwordStrength.strength
                                        ? passwordStrength.color
                                        : 'rgba(255, 255, 255, 0.1)'
                                }}
                            />
                        ))}
                    </div>
                    <p className="text-xs" style={{ color: passwordStrength.color }}>
                        {passwordStrength.label}
                    </p>
                </div>
            )}
        </div>
    );
}
