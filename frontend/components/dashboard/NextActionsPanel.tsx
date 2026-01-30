'use client';
import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { api } from '@/lib/api';
import { useStage } from '@/hooks/useStage';
import { ArrowRight, CheckCircle, AlertCircle } from 'lucide-react';

interface NextAction {
    title: string;
    description: string;
    priority: 'high' | 'medium' | 'low';
    cta: string;
    link: string;
}

export function NextActionsPanel() {
    const router = useRouter();
    const { stageStatus, progressToNextStage } = useStage();
    const [actions, setActions] = useState<NextAction[]>([]);
    const [progressing, setProgressing] = useState(false);

    useEffect(() => {
        if (stageStatus) {
            generateActions();
        }
    }, [stageStatus]);

    const generateActions = () => {
        const nextActions: NextAction[] = [];

        if (!stageStatus) return;

        // Check unlock requirements
        const unmetRequirements = stageStatus.unlock_requirements.filter(req => !req.met);

        if (unmetRequirements.length > 0) {
            nextActions.push({
                title: 'Complete Requirements to Progress',
                description: unmetRequirements[0].description,
                priority: 'high',
                cta: 'Complete Now',
                link: '/onboarding'
            });
        } else if (stageStatus.can_progress) {
            nextActions.push({
                title: 'Ready to Progress!',
                description: `You can now advance to ${stageStatus.next_stage}`,
                priority: 'high',
                cta: 'Advance Stage',
                link: '#progress'
            });
        }

        // Stage-specific actions
        switch (stageStatus.current_stage) {
            case 'dashboard_active':
                nextActions.push({
                    title: 'Talk to AI Counsellor',
                    description: 'Get personalized university recommendations',
                    priority: 'medium',
                    cta: 'Start Chat',
                    link: '/dashboard/counsellor'
                });
                break;

            case 'discovery_enabled':
                nextActions.push({
                    title: 'Explore Universities',
                    description: 'Browse universities matching your profile',
                    priority: 'high',
                    cta: 'Discover',
                    link: '/dashboard/universities'
                });
                break;

            case 'shortlist_in_progress':
                nextActions.push({
                    title: 'Build Your Shortlist',
                    description: 'Add universities to your application list',
                    priority: 'high',
                    cta: 'View Universities',
                    link: '/dashboard/universities'
                });
                break;
        }

        setActions(nextActions);
    };

    const handleActionClick = async (action: NextAction) => {
        if (action.link === '#progress') {
            setProgressing(true);
            const result = await progressToNextStage();
            if (result.success) {
                generateActions();
            }
            setProgressing(false);
        } else {
            router.push(action.link);
        }
    };

    const getPriorityColor = (priority: string) => {
        switch (priority) {
            case 'high': return 'border-rose-200 bg-rose-50';
            case 'medium': return 'border-blue-200 bg-blue-50';
            default: return 'border-slate-200 bg-slate-50';
        }
    };

    return (
        <div className="card">
            <h3 className="text-lg font-semibold mb-4">Next Actions</h3>

            {actions.length === 0 ? (
                <div className="text-center py-8 text-slate-500">
                    <CheckCircle className="w-12 h-12 mx-auto mb-3 text-green-500" />
                    <p>All caught up! Check back later for new actions.</p>
                </div>
            ) : (
                <div className="space-y-3">
                    {actions.map((action, index) => (
                        <div
                            key={index}
                            className={`border-2 rounded-lg p-4 transition-all hover:shadow-md ${getPriorityColor(action.priority)}`}
                        >
                            <div className="flex items-start justify-between gap-4">
                                <div className="flex-1">
                                    <div className="flex items-center gap-2 mb-1">
                                        <AlertCircle className="w-4 h-4 text-primary-600" />
                                        <h4 className="font-semibold text-slate-900">{action.title}</h4>
                                    </div>
                                    <p className="text-sm text-slate-600">{action.description}</p>
                                </div>

                                <button
                                    onClick={() => handleActionClick(action)}
                                    disabled={progressing}
                                    className="btn btn-primary btn-sm flex items-center gap-2 whitespace-nowrap"
                                >
                                    {action.cta}
                                    <ArrowRight className="w-4 h-4" />
                                </button>
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}
