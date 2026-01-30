import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { api } from '@/lib/api';
import { StageStatus, UserStage } from '@/lib/constants';

export function useStage() {
    const [stageStatus, setStageStatus] = useState<StageStatus | null>(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);
    const router = useRouter();

    const fetchStageStatus = async () => {
        try {
            setLoading(true);
            const response = await api.get('/api/stages/status');
            setStageStatus(response.data);
            setError(null);
        } catch (err: any) {
            console.error('Failed to fetch stage status:', err);
            setError(err.message || 'Failed to fetch stage status');
        } finally {
            setLoading(false);
        }
    };

    const progressToNextStage = async (notes?: string) => {
        try {
            const response = await api.post('/api/stages/progress', { notes });
            await fetchStageStatus(); // Refresh status
            return { success: true, data: response.data };
        } catch (err: any) {
            console.error('Failed to progress stage:', err);
            return { success: false, error: err.response?.data || err.message };
        }
    };

    const canAccessStage = (requiredStage: UserStage): boolean => {
        if (!stageStatus) return false;

        const stageOrder = [
            UserStage.ONBOARDING_REQUIRED,
            UserStage.DASHBOARD_ACTIVE,
            UserStage.DISCOVERY_ENABLED,
            UserStage.SHORTLIST_IN_PROGRESS,
            UserStage.UNIVERSITY_LOCKED,
            UserStage.APPLICATION_PREP,
        ];

        const currentLevel = stageOrder.indexOf(stageStatus.current_stage as UserStage);
        const requiredLevel = stageOrder.indexOf(requiredStage);

        return currentLevel >= requiredLevel;
    };

    useEffect(() => {
        fetchStageStatus();
    }, []);

    return {
        stageStatus,
        loading,
        error,
        refreshStageStatus: fetchStageStatus,
        progressToNextStage,
        canAccessStage,
    };
}
