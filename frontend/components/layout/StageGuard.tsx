'use client';
import { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { UserStage } from '@/lib/constants';
import { useStage } from '@/hooks/useStage';

interface StageGuardProps {
    children: React.ReactNode;
    requiredStage: UserStage;
    redirectTo?: string;
}

export function StageGuard({ children, requiredStage, redirectTo = '/blocked' }: StageGuardProps) {
    const { stageStatus, loading, canAccessStage } = useStage();
    const router = useRouter();

    useEffect(() => {
        if (!loading && stageStatus) {
            const hasAccess = canAccessStage(requiredStage);

            if (!hasAccess) {
                // Redirect to blocked page with context
                const params = new URLSearchParams({
                    required: requiredStage,
                    current: stageStatus.current_stage,
                });
                router.push(`${redirectTo}?${params.toString()}`);
            }
        }
    }, [loading, stageStatus, requiredStage, canAccessStage, router, redirectTo]);

    // Show loading state
    if (loading) {
        return (
            <div className="flex items-center justify-center min-h-screen">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
            </div>
        );
    }

    // Show nothing if no access (will redirect)
    if (!stageStatus || !canAccessStage(requiredStage)) {
        return null;
    }

    // Render children if access granted
    return <>{children}</>;
}
