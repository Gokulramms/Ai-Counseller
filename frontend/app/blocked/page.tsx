'use client';
import { useEffect, useState } from 'react';
import { useRouter, useSearchParams } from 'next/navigation';
import { use Stage } from '@/hooks/useStage';
import { STAGE_LABELS, STAGE_ICONS, UserStage } from '@/lib/constants';
import { CheckCircle, XCircle, ArrowRight, AlertCircle } from 'lucide-react';

export default function BlockedPage() {
    const router = useRouter();
    const searchParams = useSearchParams();
    const { stageStatus, loading, progressToNextStage } = useStage();
    const [progressing, setProgressing] = useState(false);

    const requiredStage = searchParams.get('required') as UserStage | null;
    const currentStageParam = searchParams.get('current') as UserStage | null;

    const currentStage = stageStatus?.current_stage || currentStageParam;
    const requirements = stageStatus?.unlock_requirements || [];
    const allRequirementsMet = requirements.every(req => req.met);

    const handleProgress = async () => {
        setProgressing(true);
        const result = await progressToNextStage();

        if (result.success) {
            router.push('/dashboard');
        } else {
            alert(result.error?.message || 'Failed to progress. Please try again.');
        }
        setProgressing(false);
    };

    const handleNavigateToFix = () => {
        if (currentStage === UserStage.ONBOARDING_REQUIRED) {
            router.push('/onboarding');
        } else {
            router.push('/dashboard');
        }
    };

    if (loading) {
        return (
            <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50 flex items-center justify-center">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
            </div>
        );
    }

    return (
        <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50 flex items-center justify-center p-8">
            <div className="max-w-2xl w-full">
                <div className="card text-center">
                    <div className="w-20 h-20 mx-auto mb-6 bg-amber-100 rounded-full flex items-center justify-center">
                        <AlertCircle className="w-10 h-10 text-amber-600" />
                    </div>

                    <h1 className="text-3xl font-bold mb-2 text-slate-900">Stage Locked</h1>
                    <p className="text-lg text-slate-600 mb-8">
                        You need to complete a few steps before accessing this feature.
                    </p>

                    {currentStage && (
                        <div className="bg-blue-50 border border-blue-200 rounded-lg p-4 mb-6">
                            <div className="flex items-center justify-center gap-3">
                                <span className="text-3xl">{STAGE_ICONS[currentStage as UserStage]}</span>
                                <div className="text-left">
                                    <div className="text-sm text-blue-600 font-medium">Current Stage</div>
                                    <div className="text-lg font-semibold text-blue-900">
                                        {STAGE_LABELS[currentStage as UserStage]}
                                    </div>
                                </div>
                            </div>
                        </div>
                    )}

                    {requirements.length > 0 && (
                        <div className="mb-8">
                            <h2 className="text-xl font-semibold mb-4 text-left">Requirements to Proceed:</h2>
                            <div className="space-y-3">
                                {requirements.map((req, index) => (
                                    <div
                                        key={index}
                                        className={`flex items-start gap-3 p-4 rounded-lg border-2 text-left ${req.met ? 'bg-green-50 border-green-200' : 'bg-slate-50 border-slate-200'
                                            }`}
                                    >
                                        {req.met ? (
                                            <CheckCircle className="w-6 h-6 text-green-600 flex-shrink-0" />
                                        ) : (
                                            <XCircle className="w-6 h-6 text-slate-400 flex-shrink-0" />
                                        )}
                                        <p className={`font-medium ${req.met ? 'text-green-900' : 'text-slate-700'}`}>
                                            {req.description}
                                        </p>
                                    </div>
                                ))}
                            </div>
                        </div>
                    )}

                    <div className="flex gap-4 justify-center">
                        {allRequirementsMet ? (
                            <button onClick={handleProgress} disabled={progressing} className="btn btn-primary flex items-center gap-2">
                                {progressing ? (
                                    <>
                                        <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white"></div>
                                        Progressing...
                                    </>
                                ) : (
                                    <>
                                        Continue <ArrowRight className="w-4 h-4" />
                                    </>
                                )}
                            </button>
                        ) : (
                            <button onClick={handleNavigateToFix} className="btn btn-primary flex items-center gap-2">
                                Complete Requirements <ArrowRight className="w-4 h-4" />
                            </button>
                        )}
                        <button onClick={() => router.push('/dashboard')} className="btn btn-outline">
                            Back to Dashboard
                        </button>
                    </div>
                </div>

                <p className="text-center text-sm text-slate-500 mt-6">
                    Need help? Contact support or check our <a href="#" className="text-primary-600 hover:underline">guide</a>.
                </p>
            </div>
        </div>
    );
}
