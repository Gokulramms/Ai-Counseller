'use client';
import { useStage } from '@/hooks/useStage';
import { STAGE_LABELS, STAGE_ICONS, STAGE_ORDER, UserStage } from '@/lib/constants';
import { Check, Lock } from 'lucide-react';

export function StageProgressTimeline() {
    const { stageStatus, loading } = useStage();

    if (loading || !stageStatus) {
        return <div className="animate-pulse h-32 bg-slate-200 rounded-lg"></div>;
    }

    const currentStageIndex = STAGE_ORDER.indexOf(stageStatus.current_stage as UserStage);

    return (
        <div className="card">
            <h3 className="text-lg font-semibold mb-6">Your Journey</h3>

            <div className="relative">
                {/* Progress Line */}
                <div className="absolute left-6 top-0 bottom-0 w-0.5 bg-slate-200"></div>
                <div
                    className="absolute left-6 top-0 w-0.5 bg-primary-600 transition-all duration-500"
                    style={{ height: `${(currentStageIndex / (STAGE_ORDER.length - 1)) * 100}%` }}
                ></div>

                {/* Stage Nodes */}
                <div className="space-y-8 relative">
                    {STAGE_ORDER.map((stage, index) => {
                        const isCompleted = index < currentStageIndex;
                        const isCurrent = index === currentStageIndex;
                        const isLocked = index > currentStageIndex;

                        return (
                            <div key={stage} className="flex items-start gap-4">
                                {/* Node */}
                                <div className={`
                                    relative z-10 w-12 h-12 rounded-full flex items-center justify-center text-xl
                                    transition-all duration-300
                                    ${isCompleted ? 'bg-primary-600 text-white' : ''}
                                    ${isCurrent ? 'bg-primary-600 text-white ring-4 ring-primary-100' : ''}
                                    ${isLocked ? 'bg-slate-200 text-slate-400' : ''}
                                `}>
                                    {isCompleted ? <Check className="w-6 h-6" /> :
                                        isLocked ? <Lock className="w-5 h-5" /> :
                                            STAGE_ICONS[stage]}
                                </div>

                                {/* Content */}
                                <div className="flex-1 pt-2">
                                    <div className={`font-semibold ${isCurrent ? 'text-primary-600' : isLocked ? 'text-slate-400' : 'text-slate-900'}`}>
                                        {STAGE_LABELS[stage]}
                                    </div>
                                    {isCurrent && (
                                        <div className="text-sm text-slate-600 mt-1">
                                            {stageStatus.stage_info.description}
                                        </div>
                                    )}
                                </div>
                            </div>
                        );
                    })}
                </div>
            </div>
        </div>
    );
}
