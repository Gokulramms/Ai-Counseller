'use client';
import { useEffect, useState } from 'react';
import api from '@/lib/api';
import { Search, MapPin, DollarSign, GraduationCap, Heart, TrendingUp, Users, Award, Send, X, Filter } from 'lucide-react';

interface University {
    id: number;
    name: string;
    country: string;
    city: string;
    ranking: number;
    tuition_fee: number;
    program_type: string;
    image_url?: string;
    description?: string;
    acceptance_rate?: number;
    min_gpa?: number;
    student_population?: number;
}

export default function UniversitiesPage() {
    const [universities, setUniversities] = useState<University[]>([]);
    const [loading, setLoading] = useState(true);
    const [search, setSearch] = useState('');
    const [selectedCountry, setSelectedCountry] = useState('');
    const [showFilters, setShowFilters] = useState(false);
    const [maxBudget, setMaxBudget] = useState<number | null>(null);
    const [showApplicationModal, setShowApplicationModal] = useState(false);
    const [selectedUniversity, setSelectedUniversity] = useState<University | null>(null);
    const [applicationData, setApplicationData] = useState({
        intended_major: '',
        start_term: '',
        funding_required: false,
        additional_info: ''
    });

    useEffect(() => {
        fetchUniversities();
    }, []);

    const fetchUniversities = async () => {
        try {
            const response = await api.get('/api/universities/list');
            setUniversities(response.data);
        } catch (error) {
            console.error('Failed to fetch universities:', error);
        } finally {
            setLoading(false);
        }
    };

    const handleShortlist = async (universityId: number) => {
        try {
            await api.post('/api/universities/shortlist', { university_id: universityId });
            alert('✅ University added to shortlist!');
        } catch (error: any) {
            alert(error.response?.data?.detail || 'Failed to shortlist');
        }
    };

    const handleApplyClick = (university: University) => {
        setSelectedUniversity(university);
        setShowApplicationModal(true);
    };

    const handleSubmitApplication = async () => {
        if (!selectedUniversity) return;

        try {
            await api.post('/api/applications/create', {
                university_id: selectedUniversity.id,
                ...applicationData
            });
            alert('✅ Application created successfully!');
            setShowApplicationModal(false);
            setApplicationData({
                intended_major: '',
                start_term: '',
                funding_required: false,
                additional_info: ''
            });
        } catch (error: any) {
            alert(error.response?.data?.detail || 'Failed to create application');
        }
    };

    const filteredUniversities = universities.filter(uni => {
        const matchesSearch = uni.name.toLowerCase().includes(search.toLowerCase()) ||
            uni.city.toLowerCase().includes(search.toLowerCase());
        const matchesCountry = !selectedCountry || uni.country === selectedCountry;
        const matchesBudget = !maxBudget || uni.tuition_fee <= maxBudget;
        return matchesSearch && matchesCountry && matchesBudget;
    });

    const countries = Array.from(new Set(universities.map(u => u.country)));

    if (loading) {
        return (
            <div className="flex items-center justify-center h-96" style={{ background: 'var(--bg-primary)' }}>
                <div className="text-center">
                    <div className="spinner mx-auto mb-4"></div>
                    <p style={{ color: 'var(--text-secondary)' }} className="font-medium">Loading universities...</p>
                </div>
            </div>
        );
    }

    return (
        <div className="max-w-7xl mx-auto" style={{ background: 'var(--bg-primary)', minHeight: '100vh', padding: '2rem' }}>
            {/* Header */}
            <div className="mb-8">
                <h1 className="text-5xl font-bold gradient-text mb-3">
                    Discover Your Dream University
                </h1>
                <p className="text-lg" style={{ color: 'var(--text-secondary)' }}>
                    Browse {universities.length} world-class universities and find your perfect match
                </p>
            </div>

            {/* Search & Filters */}
            <div className="card mb-8">
                <div className="space-y-4">
                    {/* Search Bar */}
                    <div className="relative">
                        <Search className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5" style={{ color: 'var(--text-muted)' }} />
                        <input
                            type="text"
                            placeholder="Search universities by name or city..."
                            value={search}
                            onChange={(e) => setSearch(e.target.value)}
                            className="w-full pl-12 pr-4 py-4 rounded-xl text-lg"
                            style={{
                                background: 'var(--bg-secondary)',
                                border: '1px solid rgba(255, 255, 255, 0.1)',
                                color: 'var(--text-primary)'
                            }}
                        />
                    </div>

                    {/* Filter Toggle */}
                    <button
                        onClick={() => setShowFilters(!showFilters)}
                        className="flex items-center gap-2 font-medium"
                        style={{ color: 'var(--accent-cyan)' }}
                    >
                        <Filter className="w-5 h-5" />
                        {showFilters ? 'Hide Filters' : 'Show Filters'}
                    </button>

                    {/* Filters */}
                    {showFilters && (
                        <div className="grid md:grid-cols-2 gap-4 pt-4" style={{ borderTop: '1px solid rgba(255, 255, 255, 0.1)' }}>
                            <div>
                                <label className="block text-sm font-medium mb-2" style={{ color: 'var(--text-secondary)' }}>Country</label>
                                <select
                                    value={selectedCountry}
                                    onChange={(e) => setSelectedCountry(e.target.value)}
                                    className="w-full px-4 py-3 rounded-lg"
                                    style={{
                                        background: 'var(--bg-secondary)',
                                        border: '1px solid rgba(255, 255, 255, 0.1)',
                                        color: 'var(--text-primary)'
                                    }}
                                >
                                    <option value="">All Countries</option>
                                    {countries.map(country => (
                                        <option key={country} value={country}>{country}</option>
                                    ))}
                                </select>
                            </div>
                            <div>
                                <label className="block text-sm font-medium mb-2" style={{ color: 'var(--text-secondary)' }}>Max Budget (Annual)</label>
                                <input
                                    type="number"
                                    placeholder="e.g., 50000"
                                    value={maxBudget || ''}
                                    onChange={(e) => setMaxBudget(e.target.value ? Number(e.target.value) : null)}
                                    className="w-full px-4 py-3 rounded-lg"
                                    style={{
                                        background: 'var(--bg-secondary)',
                                        border: '1px solid rgba(255, 255, 255, 0.1)',
                                        color: 'var(--text-primary)'
                                    }}
                                />
                            </div>
                        </div>
                    )}
                </div>
            </div>

            {/* Results Count */}
            <div className="flex items-center justify-between mb-6">
                <p style={{ color: 'var(--text-secondary)' }}>
                    Showing <strong style={{ color: 'var(--accent-cyan)', fontSize: '1.125rem' }}>{filteredUniversities.length}</strong> universities
                </p>
                {(selectedCountry || maxBudget) && (
                    <button
                        onClick={() => {
                            setSelectedCountry('');
                            setMaxBudget(null);
                        }}
                        className="flex items-center gap-2 text-sm"
                        style={{ color: 'var(--text-muted)' }}
                    >
                        <X className="w-4 h-4" />
                        Clear filters
                    </button>
                )}
            </div>

            {/* Universities Grid */}
            <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
                {filteredUniversities.map(university => (
                    <div key={university.id} className="card group overflow-hidden p-0" style={{ transition: 'all 0.3s ease' }}>
                        {/* University Image */}
                        <div className="relative h-48 overflow-hidden" style={{ background: 'linear-gradient(135deg, rgba(6, 182, 212, 0.2) 0%, rgba(168, 85, 247, 0.2) 100%)' }}>
                            {university.image_url ? (
                                <img
                                    src={university.image_url}
                                    alt={university.name}
                                    className="w-full h-full object-cover group-hover:scale-110"
                                    style={{ transition: 'transform 0.3s ease' }}
                                />
                            ) : (
                                <div className="w-full h-full flex items-center justify-center">
                                    <GraduationCap className="w-20 h-20" style={{ color: 'var(--accent-cyan)', opacity: 0.5 }} />
                                </div>
                            )}
                            {/* Ranking Badge */}
                            <div className="absolute top-4 right-4 px-3 py-2 rounded-full shadow-lg" style={{ background: 'rgba(255, 255, 255, 0.95)', backdropFilter: 'blur(10px)' }}>
                                <div className="flex items-center gap-1">
                                    <Award className="w-4 h-4 text-yellow-500" />
                                    <span className="text-sm font-bold text-slate-900">#{university.ranking}</span>
                                </div>
                            </div>
                        </div>

                        {/* Content */}
                        <div className="p-6">
                            <h3 className="text-xl font-bold mb-2 line-clamp-2" style={{ color: 'var(--text-primary)' }}>
                                {university.name}
                            </h3>

                            <div className="flex items-center gap-2 mb-4" style={{ color: 'var(--text-secondary)' }}>
                                <MapPin className="w-4 h-4 flex-shrink-0" />
                                <span className="text-sm">{university.city}, {university.country}</span>
                            </div>

                            {university.description && (
                                <p className="text-sm mb-4 line-clamp-2" style={{ color: 'var(--text-muted)' }}>{university.description}</p>
                            )}

                            {/* Stats Grid */}
                            <div className="grid grid-cols-2 gap-3 mb-4">
                                <div className="rounded-lg p-3" style={{ background: 'rgba(16, 185, 129, 0.1)', border: '1px solid rgba(16, 185, 129, 0.3)' }}>
                                    <div className="flex items-center gap-2 mb-1">
                                        <DollarSign className="w-4 h-4" style={{ color: 'var(--success)' }} />
                                        <span className="text-xs font-medium" style={{ color: 'var(--success)' }}>Tuition</span>
                                    </div>
                                    <p className="text-sm font-bold" style={{ color: 'var(--success)' }}>
                                        {university.tuition_fee === 0 ? 'FREE' : `$${university.tuition_fee.toLocaleString()}`}
                                    </p>
                                </div>

                                <div className="rounded-lg p-3" style={{ background: 'rgba(59, 130, 246, 0.1)', border: '1px solid rgba(59, 130, 246, 0.3)' }}>
                                    <div className="flex items-center gap-2 mb-1">
                                        <GraduationCap className="w-4 h-4" style={{ color: 'var(--accent-blue)' }} />
                                        <span className="text-xs font-medium" style={{ color: 'var(--accent-blue)' }}>Program</span>
                                    </div>
                                    <p className="text-sm font-bold line-clamp-1" style={{ color: 'var(--accent-blue)' }}>{university.program_type}</p>
                                </div>

                                {university.acceptance_rate && (
                                    <div className="rounded-lg p-3" style={{ background: 'rgba(168, 85, 247, 0.1)', border: '1px solid rgba(168, 85, 247, 0.3)' }}>
                                        <div className="flex items-center gap-2 mb-1">
                                            <TrendingUp className="w-4 h-4" style={{ color: 'var(--accent-purple)' }} />
                                            <span className="text-xs font-medium" style={{ color: 'var(--accent-purple)' }}>Accept Rate</span>
                                        </div>
                                        <p className="text-sm font-bold" style={{ color: 'var(--accent-purple)' }}>{university.acceptance_rate}%</p>
                                    </div>
                                )}

                                {university.student_population && (
                                    <div className="rounded-lg p-3" style={{ background: 'rgba(245, 158, 11, 0.1)', border: '1px solid rgba(245, 158, 11, 0.3)' }}>
                                        <div className="flex items-center gap-2 mb-1">
                                            <Users className="w-4 h-4" style={{ color: 'var(--warning)' }} />
                                            <span className="text-xs font-medium" style={{ color: 'var(--warning)' }}>Students</span>
                                        </div>
                                        <p className="text-sm font-bold" style={{ color: 'var(--warning)' }}>
                                            {(university.student_population / 1000).toFixed(0)}k
                                        </p>
                                    </div>
                                )}
                            </div>

                            {/* Action Buttons */}
                            <div className="grid grid-cols-2 gap-2">
                                <button
                                    onClick={() => handleShortlist(university.id)}
                                    className="btn-secondary flex items-center justify-center gap-2"
                                >
                                    <Heart className="w-4 h-4" />
                                    Shortlist
                                </button>
                                <button
                                    onClick={() => handleApplyClick(university)}
                                    className="btn-primary flex items-center justify-center gap-2"
                                >
                                    <Send className="w-4 h-4" />
                                    Apply Now
                                </button>
                            </div>
                        </div>
                    </div>
                ))}
            </div>

            {/* Empty State */}
            {filteredUniversities.length === 0 && (
                <div className="text-center py-16">
                    <div className="w-24 h-24 rounded-full flex items-center justify-center mx-auto mb-4" style={{ background: 'var(--bg-card)' }}>
                        <Search className="w-12 h-12" style={{ color: 'var(--text-muted)' }} />
                    </div>
                    <h3 className="text-2xl font-bold mb-2" style={{ color: 'var(--text-primary)' }}>No universities found</h3>
                    <p className="mb-6" style={{ color: 'var(--text-secondary)' }}>Try adjusting your search or filters</p>
                    <button
                        onClick={() => {
                            setSearch('');
                            setSelectedCountry('');
                            setMaxBudget(null);
                        }}
                        className="btn-secondary"
                    >
                        Clear all filters
                    </button>
                </div>
            )}

            {/* Application Modal */}
            {showApplicationModal && selectedUniversity && (
                <div className="fixed inset-0 flex items-center justify-center z-50" style={{ background: 'rgba(0, 0, 0, 0.8)' }}>
                    <div className="card max-w-2xl w-full mx-4 max-h-[90vh] overflow-y-auto">
                        <div className="flex justify-between items-center mb-6">
                            <h2 className="text-2xl font-bold" style={{ color: 'var(--text-primary)' }}>
                                Apply to {selectedUniversity.name}
                            </h2>
                            <button onClick={() => setShowApplicationModal(false)} style={{ color: 'var(--text-muted)' }}>
                                <X className="w-6 h-6" />
                            </button>
                        </div>

                        <div className="space-y-4">
                            <div>
                                <label className="block text-sm font-medium mb-2" style={{ color: 'var(--text-secondary)' }}>Intended Major</label>
                                <input
                                    type="text"
                                    value={applicationData.intended_major}
                                    onChange={(e) => setApplicationData({ ...applicationData, intended_major: e.target.value })}
                                    placeholder="e.g., Computer Science"
                                    className="w-full px-4 py-3 rounded-lg"
                                    style={{
                                        background: 'var(--bg-secondary)',
                                        border: '1px solid rgba(255, 255, 255, 0.1)',
                                        color: 'var(--text-primary)'
                                    }}
                                />
                            </div>

                            <div>
                                <label className="block text-sm font-medium mb-2" style={{ color: 'var(--text-secondary)' }}>Start Term</label>
                                <input
                                    type="text"
                                    value={applicationData.start_term}
                                    onChange={(e) => setApplicationData({ ...applicationData, start_term: e.target.value })}
                                    placeholder="e.g., Fall 2024"
                                    className="w-full px-4 py-3 rounded-lg"
                                    style={{
                                        background: 'var(--bg-secondary)',
                                        border: '1px solid rgba(255, 255, 255, 0.1)',
                                        color: 'var(--text-primary)'
                                    }}
                                />
                            </div>

                            <div>
                                <label className="flex items-center gap-2">
                                    <input
                                        type="checkbox"
                                        checked={applicationData.funding_required}
                                        onChange={(e) => setApplicationData({ ...applicationData, funding_required: e.target.checked })}
                                        className="w-4 h-4"
                                    />
                                    <span style={{ color: 'var(--text-secondary)' }}>I require funding/scholarship</span>
                                </label>
                            </div>

                            <div>
                                <label className="block text-sm font-medium mb-2" style={{ color: 'var(--text-secondary)' }}>Additional Information</label>
                                <textarea
                                    value={applicationData.additional_info}
                                    onChange={(e) => setApplicationData({ ...applicationData, additional_info: e.target.value })}
                                    placeholder="Any additional information you'd like to share..."
                                    rows={4}
                                    className="w-full px-4 py-3 rounded-lg"
                                    style={{
                                        background: 'var(--bg-secondary)',
                                        border: '1px solid rgba(255, 255, 255, 0.1)',
                                        color: 'var(--text-primary)'
                                    }}
                                />
                            </div>

                            <div className="flex gap-3 pt-4">
                                <button
                                    onClick={() => setShowApplicationModal(false)}
                                    className="btn-secondary flex-1"
                                >
                                    Cancel
                                </button>
                                <button
                                    onClick={handleSubmitApplication}
                                    className="btn-primary flex-1"
                                >
                                    Submit Application
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            )}
        </div>
    );
}
