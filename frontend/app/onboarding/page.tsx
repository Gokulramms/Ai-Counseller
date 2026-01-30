'use client';
import { useState } from 'react';
import { useRouter } from 'next/navigation';
import api from '@/lib/api';
import { GraduationCap, DollarSign, Globe, Target, Briefcase, Calendar } from 'lucide-react';

export default function OnboardingPage() {
    const router = useRouter();
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState('');

    const [formData, setFormData] = useState({
        degree: '',
        gpa: '',
        field_of_study: '',
        preferred_countries: [] as string[],
        programs: [] as string[],
        career_goals: '',
        tuition_budget: '',
        living_budget: '',
        work_experience_years: '0',
        extracurriculars: ''
    });

    const countries = ['USA', 'UK', 'Canada', 'Australia', 'Germany', 'Netherlands', 'Singapore'];
    const programTypes = ['Computer Science', 'Business', 'Engineering', 'Data Science', 'MBA', 'Medicine'];

    const handleCountryToggle = (country: string) => {
        setFormData(prev => ({
            ...prev,
            preferred_countries: prev.preferred_countries.includes(country)
                ? prev.preferred_countries.filter(c => c !== country)
                : [...prev.preferred_countries, country]
        }));
    };

    const handleProgramToggle = (program: string) => {
        setFormData(prev => ({
            ...prev,
            programs: prev.programs.includes(program)
                ? prev.programs.filter(p => p !== program)
                : [...prev.programs, program]
        }));
    };

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        setError('');
        setLoading(true);

        try {
            await api.post('/api/onboarding/profile', {
                ...formData,
                gpa: parseFloat(formData.gpa),
                tuition_budget: parseFloat(formData.tuition_budget),
                living_budget: parseFloat(formData.living_budget),
                work_experience_years: parseFloat(formData.work_experience_years),
                exam_scores: {},
                exam_dates: {}
            });
            router.push('/dashboard');
        } catch (err: any) {
            setError(err.response?.data?.detail || 'Failed to save profile. Please try again.');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-purple-50 py-12 px-4">
            <div className="max-w-3xl mx-auto">
                <div className="text-center mb-8">
                    <h1 className="text-4xl font-bold mb-2">Complete Your Profile</h1>
                    <p className="text-slate-600">Help us understand your goals and preferences</p>
                </div>

                <div className="card">
                    {error && (
                        <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg mb-6">
                            {error}
                        </div>
                    )}

                    <form onSubmit={handleSubmit} className="space-y-8">
                        {/* Academic Background */}
                        <div>
                            <h2 className="text-xl font-semibold mb-4 flex items-center gap-2">
                                <GraduationCap className="w-6 h-6 text-primary-600" />
                                Academic Background
                            </h2>
                            <div className="grid md:grid-cols-2 gap-4">
                                <div>
                                    <label className="block text-sm font-medium text-slate-700 mb-2">Degree Level</label>
                                    <select
                                        value={formData.degree}
                                        onChange={(e) => setFormData({ ...formData, degree: e.target.value })}
                                        className="w-full px-4 py-3 border border-slate-300 rounded-lg focus:ring-2 focus:ring-primary-500 outline-none"
                                        required
                                    >
                                        <option value="">Select degree</option>
                                        <option value="Bachelor's">Bachelor's</option>
                                        <option value="Master's">Master's</option>
                                        <option value="PhD">PhD</option>
                                    </select>
                                </div>
                                <div>
                                    <label className="block text-sm font-medium text-slate-700 mb-2">GPA (out of 4.0)</label>
                                    <input
                                        type="number"
                                        step="0.01"
                                        min="0"
                                        max="4"
                                        value={formData.gpa}
                                        onChange={(e) => setFormData({ ...formData, gpa: e.target.value })}
                                        className="w-full px-4 py-3 border border-slate-300 rounded-lg focus:ring-2 focus:ring-primary-500 outline-none"
                                        placeholder="3.5"
                                        required
                                    />
                                </div>
                                <div className="md:col-span-2">
                                    <label className="block text-sm font-medium text-slate-700 mb-2">Field of Study</label>
                                    <input
                                        type="text"
                                        value={formData.field_of_study}
                                        onChange={(e) => setFormData({ ...formData, field_of_study: e.target.value })}
                                        className="w-full px-4 py-3 border border-slate-300 rounded-lg focus:ring-2 focus:ring-primary-500 outline-none"
                                        placeholder="e.g., Computer Science"
                                        required
                                    />
                                </div>
                            </div>
                        </div>

                        {/* Preferred Countries */}
                        <div>
                            <h2 className="text-xl font-semibold mb-4 flex items-center gap-2">
                                <Globe className="w-6 h-6 text-secondary-600" />
                                Preferred Countries
                            </h2>
                            <div className="flex flex-wrap gap-2">
                                {countries.map(country => (
                                    <button
                                        key={country}
                                        type="button"
                                        onClick={() => handleCountryToggle(country)}
                                        className={`px-4 py-2 rounded-lg border-2 transition-all ${formData.preferred_countries.includes(country)
                                                ? 'bg-primary-600 text-white border-primary-600'
                                                : 'bg-white text-slate-700 border-slate-300 hover:border-primary-400'
                                            }`}
                                    >
                                        {country}
                                    </button>
                                ))}
                            </div>
                        </div>

                        {/* Programs */}
                        <div>
                            <h2 className="text-xl font-semibold mb-4 flex items-center gap-2">
                                <Target className="w-6 h-6 text-purple-600" />
                                Programs of Interest
                            </h2>
                            <div className="flex flex-wrap gap-2">
                                {programTypes.map(program => (
                                    <button
                                        key={program}
                                        type="button"
                                        onClick={() => handleProgramToggle(program)}
                                        className={`px-4 py-2 rounded-lg border-2 transition-all ${formData.programs.includes(program)
                                                ? 'bg-secondary-600 text-white border-secondary-600'
                                                : 'bg-white text-slate-700 border-slate-300 hover:border-secondary-400'
                                            }`}
                                    >
                                        {program}
                                    </button>
                                ))}
                            </div>
                        </div>

                        {/* Budget */}
                        <div>
                            <h2 className="text-xl font-semibold mb-4 flex items-center gap-2">
                                <DollarSign className="w-6 h-6 text-green-600" />
                                Budget
                            </h2>
                            <div className="grid md:grid-cols-2 gap-4">
                                <div>
                                    <label className="block text-sm font-medium text-slate-700 mb-2">Annual Tuition Budget (USD)</label>
                                    <input
                                        type="number"
                                        value={formData.tuition_budget}
                                        onChange={(e) => setFormData({ ...formData, tuition_budget: e.target.value })}
                                        className="w-full px-4 py-3 border border-slate-300 rounded-lg focus:ring-2 focus:ring-primary-500 outline-none"
                                        placeholder="50000"
                                        required
                                    />
                                </div>
                                <div>
                                    <label className="block text-sm font-medium text-slate-700 mb-2">Monthly Living Budget (USD)</label>
                                    <input
                                        type="number"
                                        value={formData.living_budget}
                                        onChange={(e) => setFormData({ ...formData, living_budget: e.target.value })}
                                        className="w-full px-4 py-3 border border-slate-300 rounded-lg focus:ring-2 focus:ring-primary-500 outline-none"
                                        placeholder="1500"
                                        required
                                    />
                                </div>
                            </div>
                        </div>

                        {/* Additional Info */}
                        <div>
                            <h2 className="text-xl font-semibold mb-4 flex items-center gap-2">
                                <Briefcase className="w-6 h-6 text-orange-600" />
                                Additional Information
                            </h2>
                            <div className="space-y-4">
                                <div>
                                    <label className="block text-sm font-medium text-slate-700 mb-2">Work Experience (years)</label>
                                    <input
                                        type="number"
                                        step="0.5"
                                        min="0"
                                        value={formData.work_experience_years}
                                        onChange={(e) => setFormData({ ...formData, work_experience_years: e.target.value })}
                                        className="w-full px-4 py-3 border border-slate-300 rounded-lg focus:ring-2 focus:ring-primary-500 outline-none"
                                        placeholder="0"
                                    />
                                </div>
                                <div>
                                    <label className="block text-sm font-medium text-slate-700 mb-2">Career Goals</label>
                                    <textarea
                                        value={formData.career_goals}
                                        onChange={(e) => setFormData({ ...formData, career_goals: e.target.value })}
                                        className="w-full px-4 py-3 border border-slate-300 rounded-lg focus:ring-2 focus:ring-primary-500 outline-none"
                                        rows={3}
                                        placeholder="What are your career aspirations?"
                                    />
                                </div>
                            </div>
                        </div>

                        <button
                            type="submit"
                            disabled={loading}
                            className="w-full btn btn-primary py-4 text-lg disabled:opacity-50 disabled:cursor-not-allowed"
                        >
                            {loading ? 'Saving Profile...' : 'Complete Onboarding'}
                        </button>
                    </form>
                </div>
            </div>
        </div>
    );
}
