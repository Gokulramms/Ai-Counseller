'use client';
import { useEffect } from 'react';
import { useRouter, useSearchParams } from 'next/navigation';
import api from '@/lib/api';
import { setToken } from '@/lib/auth';

export default function GoogleCallbackPage() {
    const router = useRouter();
    const searchParams = useSearchParams();

    useEffect(() => {
        const handleCallback = async () => {
            const code = searchParams.get('code');
            const error = searchParams.get('error');

            if (error) {
                router.push('/auth/login?error=google_auth_failed');
                return;
            }

            if (!code) {
                router.push('/auth/login');
                return;
            }

            try {
                // Send code to backend
                const response = await api.post('/api/auth/google/callback', { code });

                // Save token
                setToken(response.data.access_token);

                // Redirect to dashboard or onboarding
                router.push('/dashboard');
            } catch (err) {
                console.error('Google auth error:', err);
                router.push('/auth/login?error=google_auth_failed');
            }
        };

        handleCallback();
    }, [searchParams, router]);

    return (
        <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-slate-50 via-blue-50 to-purple-50">
            <div className="text-center">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto mb-4"></div>
                <p className="text-slate-600">Completing Google sign-in...</p>
            </div>
        </div>
    );
}
