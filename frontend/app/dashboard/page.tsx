'use client';
import { useEffect, useState } from 'react';
import { StageProgressTimeline } from '@/components/dashboard/StageProgressTimeline';
import { ProfileStrengthCard } from '@/components/dashboard/ProfileStrengthCard';
import { NextActionsPanel } from '@/components/dashboard/NextActionsPanel';
import { useStage } from '@/hooks/useStage';

export default function DashboardPage() {
    const { stageStatus, loading } = useStage();

    if (loading) {
        return (
            <div className="flex items-center justify-center min-h-screen bg-[#0a0e27]">
                <div className="spinner"></div>
            </div>
        );
    }

    return (
        <div className="p-8 min-h-screen" style={{ background: 'var(--bg-primary)' }}>
            <div className="max-w-7xl mx-auto">
                {/* Header */}
                <div className="mb-8">
                    <h1 className="text-4xl font-bold mb-2" style={{ color: 'var(--text-primary)' }}>
                        Dashboard
                    </h1>
                    <p style={{ color: 'var(--text-secondary)' }}>
                        Track your progress and next steps in your study abroad journey
                    </p>
                </div>

                {/* Grid Layout */}
                <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
                    {/* Left Column - Progress */}
                    <div className="lg:col-span-1">
                        <StageProgressTimeline />
                    </div>

                    {/* Middle + Right Columns */}
                    <div className="lg:col-span-2 space-y-8">
                        {/* Profile Strength */}
                        <ProfileStrengthCard />

                        {/* Next Actions */}
                        <NextActionsPanel />

                        {/* Quick Stats */}
                        <div className="grid grid-cols-3 gap-4">
                            <div className="card text-center">
                                <div className="text-3xl font-bold gradient-text">0</div>
                                <div className="text-sm mt-1" style={{ color: 'var(--text-secondary)' }}>
                                    Universities Shortlisted
                                </div>
                            </div>
                            <div className="card text-center">
                                <div className="text-3xl font-bold" style={{ color: 'var(--success)' }}>0</div>
                                <div className="text-sm mt-1" style={{ color: 'var(--text-secondary)' }}>
                                    Universities Locked
                                </div>
                            </div>
                            <div className="card text-center">
                                <div className="text-3xl font-bold" style={{ color: 'var(--accent-blue)' }}>0</div>
                                <div className="text-sm mt-1" style={{ color: 'var(--text-secondary)' }}>
                                    Tasks Pending
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
}
