'use client';
import { useState } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import api from '@/lib/api';
import PasswordInput from '@/components/ui/PasswordInput';
import { Mail, ArrowRight, Sparkles } from 'lucide-react';

export default function LoginPage() {
    const router = useRouter();
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState('');

    const handleLogin = async (e: React.FormEvent) => {
        e.preventDefault();
        setLoading(true);
        setError('');

        try {
            const response = await api.post('/api/auth/login', { email, password });
            localStorage.setItem('token', response.data.access_token);
            router.push('/dashboard');
        } catch (err: any) {
            setError(err.response?.data?.detail || 'Login failed. Please check your credentials.');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="min-h-screen flex items-center justify-center relative overflow-hidden"
            style={{ background: 'var(--bg-primary)' }}>

            {/* Animated background */}
            <div className="absolute inset-0 overflow-hidden">
                <div className="absolute w-96 h-96 rounded-full blur-3xl opacity-20"
                    style={{
                        background: 'var(--gradient-cyan)',
                        top: '-10%',
                        left: '-10%',
                        animation: 'float 20s ease-in-out infinite'
                    }} />
                <div className="absolute w-96 h-96 rounded-full blur-3xl opacity-20"
                    style={{
                        background: 'var(--gradient-purple)',
                        bottom: '-10%',
                        right: '-10%',
                        animation: 'float 25s ease-in-out infinite reverse'
                    }} />
            </div>

            <div className="card max-w-md w-full mx-4 relative z-10">
                <div className="text-center mb-8">
                    <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full mb-4"
                        style={{ background: 'rgba(6, 182, 212, 0.1)', border: '1px solid var(--accent-cyan)' }}>
                        <Sparkles className="w-4 h-4" style={{ color: 'var(--accent-cyan)' }} />
                        <span className="text-sm font-medium" style={{ color: 'var(--accent-cyan)' }}>
                            AI-Powered Guidance
                        </span>
                    </div>
                    <h1 className="text-3xl font-bold gradient-text mb-2">Welcome Back</h1>
                    <p style={{ color: 'var(--text-secondary)' }}>
                        Sign in to continue your study abroad journey
                    </p>
                </div>

                {error && (
                    <div className="mb-4 p-3 rounded-lg animate-shake"
                        style={{ background: 'rgba(239, 68, 68, 0.1)', border: '1px solid var(--error)' }}>
                        <p className="text-sm" style={{ color: 'var(--error)' }}>{error}</p>
                    </div>
                )}

                <form onSubmit={handleLogin} className="space-y-4">
                    <div>
                        <label className="block text-sm font-medium mb-2" style={{ color: 'var(--text-secondary)' }}>
                            Email Address
                        </label>
                        <div className="relative">
                            <Mail className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5"
                                style={{ color: 'var(--text-muted)' }} />
                            <input
                                type="email"
                                value={email}
                                onChange={(e) => setEmail(e.target.value)}
                                placeholder="you@example.com"
                                required
                                className="w-full pl-10 pr-4 py-3 rounded-lg transition-all"
                                style={{
                                    background: 'var(--bg-secondary)',
                                    border: '1px solid rgba(255, 255, 255, 0.1)',
                                    color: 'var(--text-primary)'
                                }}
                            />
                        </div>
                    </div>

                    <div>
                        <label className="block text-sm font-medium mb-2" style={{ color: 'var(--text-secondary)' }}>
                            Password
                        </label>
                        <PasswordInput
                            value={password}
                            onChange={setPassword}
                            placeholder="Enter your password"
                            required
                        />
                    </div>

                    <div className="flex items-center justify-between text-sm">
                        <label className="flex items-center gap-2" style={{ color: 'var(--text-secondary)' }}>
                            <input type="checkbox" className="rounded" />
                            Remember me
                        </label>
                        <Link href="/auth/forgot-password" style={{ color: 'var(--accent-cyan)' }}>
                            Forgot password?
                        </Link>
                    </div>

                    <button
                        type="submit"
                        disabled={loading}
                        className="btn-primary w-full disabled:opacity-50 flex items-center justify-center gap-2"
                    >
                        {loading ? 'Signing in...' : 'Sign In'}
                        {!loading && <ArrowRight className="w-5 h-5" />}
                    </button>
                </form>

                <div className="mt-6 text-center">
                    <p className="text-sm" style={{ color: 'var(--text-muted)' }}>
                        Don't have an account?{' '}
                        <Link href="/auth/signup" style={{ color: 'var(--accent-cyan)' }} className="font-medium">
                            Sign up
                        </Link>
                    </p>
                </div>
            </div>

            <style jsx>{`
                @keyframes float {
                    0%, 100% { transform: translate(0, 0) rotate(0deg); }
                    33% { transform: translate(30px, -30px) rotate(120deg); }
                    66% { transform: translate(-20px, 20px) rotate(240deg); }
                }
                @keyframes shake {
                    0%, 100% { transform: translateX(0); }
                    25% { transform: translateX(-10px); }
                    75% { transform: translateX(10px); }
                }
                .animate-shake {
                    animation: shake 0.5s ease-in-out;
                }
            `}</style>
        </div>
    );
}
