'use client';
import { useState } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import api from '@/lib/api';
import PasswordInput from '@/components/ui/PasswordInput';
import { Mail, User, ArrowRight, Sparkles, CheckCircle } from 'lucide-react';

export default function SignupPage() {
    const router = useRouter();
    const [formData, setFormData] = useState({
        full_name: '',
        email: '',
        password: ''
    });
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState('');

    const handleSignup = async (e: React.FormEvent) => {
        e.preventDefault();
        setLoading(true);
        setError('');

        try {
            await api.post('/api/auth/signup', formData);
            router.push('/auth/login?registered=true');
        } catch (err: any) {
            setError(err.response?.data?.detail || 'Signup failed. Please try again.');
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
                        background: 'var(--gradient-purple)',
                        top: '-10%',
                        right: '-10%',
                        animation: 'float 20s ease-in-out infinite'
                    }} />
                <div className="absolute w-96 h-96 rounded-full blur-3xl opacity-20"
                    style={{
                        background: 'var(--gradient-cyan)',
                        bottom: '-10%',
                        left: '-10%',
                        animation: 'float 25s ease-in-out infinite reverse'
                    }} />
            </div>

            <div className="card max-w-md w-full mx-4 relative z-10">
                <div className="text-center mb-8">
                    <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full mb-4"
                        style={{ background: 'rgba(168, 85, 247, 0.1)', border: '1px solid var(--accent-purple)' }}>
                        <Sparkles className="w-4 h-4" style={{ color: 'var(--accent-purple)' }} />
                        <span className="text-sm font-medium" style={{ color: 'var(--accent-purple)' }}>
                            Start Your Journey
                        </span>
                    </div>
                    <h1 className="text-3xl font-bold gradient-text mb-2">Create Account</h1>
                    <p style={{ color: 'var(--text-secondary)' }}>
                        Join thousands of students achieving their study abroad dreams
                    </p>
                </div>

                {error && (
                    <div className="mb-4 p-3 rounded-lg animate-shake"
                        style={{ background: 'rgba(239, 68, 68, 0.1)', border: '1px solid var(--error)' }}>
                        <p className="text-sm" style={{ color: 'var(--error)' }}>{error}</p>
                    </div>
                )}

                <form onSubmit={handleSignup} className="space-y-4">
                    <div>
                        <label className="block text-sm font-medium mb-2" style={{ color: 'var(--text-secondary)' }}>
                            Full Name
                        </label>
                        <div className="relative">
                            <User className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5"
                                style={{ color: 'var(--text-muted)' }} />
                            <input
                                type="text"
                                value={formData.full_name}
                                onChange={(e) => setFormData({ ...formData, full_name: e.target.value })}
                                placeholder="John Doe"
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
                            Email Address
                        </label>
                        <div className="relative">
                            <Mail className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5"
                                style={{ color: 'var(--text-muted)' }} />
                            <input
                                type="email"
                                value={formData.email}
                                onChange={(e) => setFormData({ ...formData, email: e.target.value })}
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
                            value={formData.password}
                            onChange={(value) => setFormData({ ...formData, password: value })}
                            placeholder="Create a strong password"
                            showStrength
                            required
                        />
                    </div>

                    <div className="flex items-start gap-2 text-sm">
                        <input type="checkbox" required className="mt-1" />
                        <p style={{ color: 'var(--text-secondary)' }}>
                            I agree to the{' '}
                            <Link href="/terms" style={{ color: 'var(--accent-cyan)' }}>Terms of Service</Link>
                            {' '}and{' '}
                            <Link href="/privacy" style={{ color: 'var(--accent-cyan)' }}>Privacy Policy</Link>
                        </p>
                    </div>

                    <button
                        type="submit"
                        disabled={loading}
                        className="btn-primary w-full disabled:opacity-50 flex items-center justify-center gap-2"
                    >
                        {loading ? 'Creating account...' : 'Create Account'}
                        {!loading && <ArrowRight className="w-5 h-5" />}
                    </button>
                </form>

                <div className="mt-6">
                    <div className="relative">
                        <div className="absolute inset-0 flex items-center">
                            <div className="w-full border-t" style={{ borderColor: 'rgba(255, 255, 255, 0.1)' }} />
                        </div>
                        <div className="relative flex justify-center text-sm">
                            <span className="px-2" style={{ background: 'var(--bg-card)', color: 'var(--text-muted)' }}>
                                What you'll get
                            </span>
                        </div>
                    </div>

                    <div className="mt-4 space-y-2">
                        {[
                            'Personalized AI guidance',
                            'Smart university recommendations',
                            'Application tracking',
                            'Free forever'
                        ].map((benefit) => (
                            <div key={benefit} className="flex items-center gap-2">
                                <CheckCircle className="w-4 h-4" style={{ color: 'var(--success)' }} />
                                <span className="text-sm" style={{ color: 'var(--text-secondary)' }}>{benefit}</span>
                            </div>
                        ))}
                    </div>
                </div>

                <div className="mt-6 text-center">
                    <p className="text-sm" style={{ color: 'var(--text-muted)' }}>
                        Already have an account?{' '}
                        <Link href="/auth/login" style={{ color: 'var(--accent-cyan)' }} className="font-medium">
                            Sign in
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
