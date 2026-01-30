'use client';
import { useEffect, useState } from 'react';
import { api } from '@/lib/api';
import { TrendingUp, TrendingDown, Minus } from 'lucide-react';

interface ProfileStrength {
    overall_score: number;
    academic_score: number;
    exam_score: number;
    budget_score: number;
    experience_score: number;
    goal_clarity_score: number;
    completeness_percent: number;
    strengths: string[];
    gaps: string[];
    recommendations: string[];
    grade: string;
}

export function ProfileStrengthCard() {
    const [strength, setStrength] = useState<ProfileStrength | null>(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetchProfileStrength();
    }, []);

    const fetchProfileStrength = async () => {
        try {
            const response = await api.get('/api/profile/strength');
            setStrength(response.data);
        } catch (err) {
            console.error('Failed to fetch profile strength:', err);
        } finally {
            setLoading(false);
        }
    };

    if (loading) {
        return <div className="card animate-pulse h-64"></div>;
    }

    if (!strength) {
        return null;
    }

    const getScoreColor = (score: number) => {
        if (score >= 80) return 'text-green-600 bg-green-100';
        if (score >= 60) return 'text-blue-600 bg-blue-100';
        if (score >= 40) return 'text-yellow-600 bg-yellow-100';
        return 'text-red-600 bg-red-100';
    };

    const getGradeColor = (grade: string) => {
        if (grade.startsWith('A')) return 'text-green-600 bg-green-50 border-green-200';
        if (grade.startsWith('B')) return 'text-blue-600 bg-blue-50 border-blue-200';
        if (grade.startsWith('C')) return 'text-yellow-600 bg-yellow-50 border-yellow-200';
        return 'text-red-600 bg-red-50 border-red-200';
    };

    return (
        <div className="card">
            <div className="flex items-center justify-between mb-6">
                <h3 className="text-lg font-semibold">Profile Strength</h3>
                <div className={`px-4 py-2 rounded-lg border-2 font-bold text-2xl ${getGradeColor(strength.grade)}`}>
                    {strength.grade}
                </div>
            </div>

            {/* Overall Score Ring */}
            <div className="flex items-center gap-6 mb-6">
                <div className="relative w-32 h-32">
                    <svg className="w-full h-full transform -rotate-90">
                        <circle cx="64" cy="64" r="56" stroke="#e2e8f0" strokeWidth="12" fill="none" />
                        <circle
                            cx="64"
                            cy="64"
                            r="56"
                            stroke="#3b82f6"
                            strokeWidth="12"
                            fill="none"
                            strokeDasharray={`${strength.overall_score * 3.51} 351`}
                            className="transition-all duration-1000"
                        />
                    </svg>
                    <div className="absolute inset-0 flex flex-col items-center justify-center">
                        <div className="text-3xl font-bold text-primary-600">{strength.overall_score}</div>
                        <div className="text-xs text-slate-500">Overall</div>
                    </div>
                </div>

                <div className="flex-1">
                    <div className="text-sm text-slate-600 mb-2">Profile Completeness</div>
                    <div className="w-full bg-slate-200 rounded-full h-3">
                        <div
                            className="bg-primary-600 h-3 rounded-full transition-all duration-1000"
                            style={{ width: `${strength.completeness_percent}%` }}
                        ></div>
                    </div>
                    <div className="text-xs text-slate-500 mt-1">{strength.completeness_percent}% complete</div>
                </div>
            </div>

            {/* Component Scores */}
            <div className="grid grid-cols-2 gap-3 mb-6">
                {[
                    { label: 'Academic', score: strength.academic_score },
                    { label: 'Exams', score: strength.exam_score },
                    { label: 'Budget', score: strength.budget_score },
                    { label: 'Experience', score: strength.experience_score },
                ].map((item) => (
                    <div key={item.label} className="bg-slate-50 rounded-lg p-3">
                        <div className="text-xs text-slate-600 mb-1">{item.label}</div>
                        <div className={`text-lg font-bold px-2 py-1 rounded inline-block ${getScoreColor(item.score)}`}>
                            {item.score}
                        </div>
                    </div>
                ))}
            </div>

            {/* Strengths & Gaps */}
            <div className="space-y-3">
                {strength.strengths.length > 0 && (
                    <div>
                        <div className="flex items-center gap-2 text-sm font-medium text-green-600 mb-2">
                            <TrendingUp className="w-4 h-4" /> Strengths
                        </div>
                        <ul className="text-sm text-slate-700 space-y-1">
                            {strength.strengths.map((s, i) => (
                                <li key={i} className="flex items-start gap-2">
                                    <span className="text-green-600">✓</span>
                                    <span>{s}</span>
                                </li>
                            ))}
                        </ul>
                    </div>
                )}

                {strength.gaps.length > 0 && (
                    <div>
                        <div className="flex items-center gap-2 text-sm font-medium text-amber-600 mb-2">
                            <TrendingDown className="w-4 h-4" /> Areas to Improve
                        </div>
                        <ul className="text-sm text-slate-700 space-y-1">
                            {strength.gaps.map((g, i) => (
                                <li key={i} className="flex items-start gap-2">
                                    <span className="text-amber-600">!</span>
                                    <span>{g}</span>
                                </li>
                            ))}
                        </ul>
                    </div>
                )}
            </div>
        </div>
    );
}
