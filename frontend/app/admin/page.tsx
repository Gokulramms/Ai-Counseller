'use client';
import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import api from '@/lib/api';
import { CheckCircle, XCircle, Clock, FileText, Mail, User, GraduationCap, Calendar } from 'lucide-react';

interface Application {
    id: number;
    user_id: number;
    university_id: number;
    status: string;
    intended_major: string;
    start_term: string;
    funding_required: boolean;
    additional_info: string;
    created_at: string;
    submitted_at: string;
    user: {
        email: string;
        id: number;
    };
    university: {
        name: string;
        country: string;
        city: string;
    };
}

export default function AdminPortalPage() {
    const router = useRouter();
    const [applications, setApplications] = useState<Application[]>([]);
    const [loading, setLoading] = useState(true);
    const [filter, setFilter] = useState('all');
    const [selectedApp, setSelectedApp] = useState<Application | null>(null);
    const [actionLoading, setActionLoading] = useState(false);
    const [adminNotes, setAdminNotes] = useState('');
    const [rejectionReason, setRejectionReason] = useState('');

    useEffect(() => {
        fetchApplications();
    }, []);

    const fetchApplications = async () => {
        try {
            const response = await api.get('/api/applications/admin/all');
            setApplications(response.data);
        } catch (error: any) {
            if (error.response?.status === 401 || error.response?.status === 403) {
                router.push('/admin/login');
            }
            console.error('Failed to fetch applications:', error);
        } finally {
            setLoading(false);
        }
    };

    const handleApprove = async (appId: number) => {
        setActionLoading(true);
        try {
            await api.post(`/api/applications/admin/${appId}/approve`, {
                admin_notes: adminNotes
            });
            alert('✅ Application approved! Email sent to student.');
            setSelectedApp(null);
            setAdminNotes('');
            fetchApplications();
        } catch (error) {
            alert('Failed to approve application');
        } finally {
            setActionLoading(false);
        }
    };

    const handleReject = async (appId: number) => {
        if (!rejectionReason.trim()) {
            alert('Please provide a rejection reason');
            return;
        }
        setActionLoading(true);
        try {
            await api.post(`/api/applications/admin/${appId}/reject`, {
                rejection_reason: rejectionReason,
                admin_notes: adminNotes
            });
            alert('✅ Application rejected. Email sent to student.');
            setSelectedApp(null);
            setAdminNotes('');
            setRejectionReason('');
            fetchApplications();
        } catch (error) {
            alert('Failed to reject application');
        } finally {
            setActionLoading(false);
        }
    };

    const filteredApplications = applications.filter(app => {
        if (filter === 'all') return true;
        return app.status === filter;
    });

    const getStatusBadge = (status: string) => {
        const styles: any = {
            draft: { bg: 'rgba(148, 163, 184, 0.2)', color: 'var(--text-muted)', border: '1px solid var(--text-muted)' },
            submitted: { bg: 'rgba(6, 182, 212, 0.2)', color: 'var(--accent-cyan)', border: '1px solid var(--accent-cyan)' },
            under_review: { bg: 'rgba(245, 158, 11, 0.2)', color: 'var(--warning)', border: '1px solid var(--warning)' },
            approved: { bg: 'rgba(16, 185, 129, 0.2)', color: 'var(--success)', border: '1px solid var(--success)' },
            rejected: { bg: 'rgba(239, 68, 68, 0.2)', color: 'var(--error)', border: '1px solid var(--error)' }
        };
        const style = styles[status] || styles.draft;
        return (
            <span className="badge" style={style}>
                {status.replace('_', ' ').toUpperCase()}
            </span>
        );
    };

    if (loading) {
        return (
            <div className="flex items-center justify-center min-h-screen" style={{ background: 'var(--bg-primary)' }}>
                <div className="spinner"></div>
            </div>
        );
    }

    return (
        <div style={{ background: 'var(--bg-primary)', minHeight: '100vh', padding: '2rem' }}>
            <div className="max-w-7xl mx-auto">
                {/* Header */}
                <div className="mb-8">
                    <h1 className="text-4xl font-bold gradient-text mb-2">Admin Portal</h1>
                    <p style={{ color: 'var(--text-secondary)' }}>
                        Manage student applications and send notifications
                    </p>
                </div>

                {/* Stats */}
                <div className="grid grid-cols-4 gap-4 mb-8">
                    <div className="card text-center">
                        <div className="text-3xl font-bold" style={{ color: 'var(--accent-cyan)' }}>
                            {applications.length}
                        </div>
                        <div className="text-sm mt-1" style={{ color: 'var(--text-secondary)' }}>Total Applications</div>
                    </div>
                    <div className="card text-center">
                        <div className="text-3xl font-bold" style={{ color: 'var(--warning)' }}>
                            {applications.filter(a => a.status === 'submitted').length}
                        </div>
                        <div className="text-sm mt-1" style={{ color: 'var(--text-secondary)' }}>Pending Review</div>
                    </div>
                    <div className="card text-center">
                        <div className="text-3xl font-bold" style={{ color: 'var(--success)' }}>
                            {applications.filter(a => a.status === 'approved').length}
                        </div>
                        <div className="text-sm mt-1" style={{ color: 'var(--text-secondary)' }}>Approved</div>
                    </div>
                    <div className="card text-center">
                        <div className="text-3xl font-bold" style={{ color: 'var(--error)' }}>
                            {applications.filter(a => a.status === 'rejected').length}
                        </div>
                        <div className="text-sm mt-1" style={{ color: 'var(--text-secondary)' }}>Rejected</div>
                    </div>
                </div>

                {/* Filters */}
                <div className="card mb-6">
                    <div className="flex gap-2">
                        {['all', 'submitted', 'under_review', 'approved', 'rejected'].map(status => (
                            <button
                                key={status}
                                onClick={() => setFilter(status)}
                                className={filter === status ? 'btn-primary' : 'btn-secondary'}
                            >
                                {status.replace('_', ' ').toUpperCase()}
                            </button>
                        ))}
                    </div>
                </div>

                {/* Applications Table */}
                <div className="card overflow-x-auto">
                    <table className="w-full">
                        <thead>
                            <tr style={{ borderBottom: '1px solid rgba(255, 255, 255, 0.1)' }}>
                                <th className="text-left p-4" style={{ color: 'var(--text-secondary)' }}>Student</th>
                                <th className="text-left p-4" style={{ color: 'var(--text-secondary)' }}>University</th>
                                <th className="text-left p-4" style={{ color: 'var(--text-secondary)' }}>Major</th>
                                <th className="text-left p-4" style={{ color: 'var(--text-secondary)' }}>Term</th>
                                <th className="text-left p-4" style={{ color: 'var(--text-secondary)' }}>Status</th>
                                <th className="text-left p-4" style={{ color: 'var(--text-secondary)' }}>Actions</th>
                            </tr>
                        </thead>
                        <tbody>
                            {filteredApplications.map(app => (
                                <tr key={app.id} style={{ borderBottom: '1px solid rgba(255, 255, 255, 0.05)' }}>
                                    <td className="p-4">
                                        <div className="flex items-center gap-2">
                                            <User className="w-4 h-4" style={{ color: 'var(--accent-cyan)' }} />
                                            <span style={{ color: 'var(--text-primary)' }}>{app.user.email}</span>
                                        </div>
                                    </td>
                                    <td className="p-4">
                                        <div style={{ color: 'var(--text-primary)' }}>{app.university.name}</div>
                                        <div className="text-sm" style={{ color: 'var(--text-muted)' }}>
                                            {app.university.city}, {app.university.country}
                                        </div>
                                    </td>
                                    <td className="p-4" style={{ color: 'var(--text-secondary)' }}>{app.intended_major}</td>
                                    <td className="p-4" style={{ color: 'var(--text-secondary)' }}>{app.start_term}</td>
                                    <td className="p-4">{getStatusBadge(app.status)}</td>
                                    <td className="p-4">
                                        <button
                                            onClick={() => setSelectedApp(app)}
                                            className="btn-secondary text-sm"
                                        >
                                            Review
                                        </button>
                                    </td>
                                </tr>
                            ))}
                        </tbody>
                    </table>

                    {filteredApplications.length === 0 && (
                        <div className="text-center py-12">
                            <FileText className="w-12 h-12 mx-auto mb-4" style={{ color: 'var(--text-muted)' }} />
                            <p style={{ color: 'var(--text-secondary)' }}>No applications found</p>
                        </div>
                    )}
                </div>
            </div>

            {/* Review Modal */}
            {selectedApp && (
                <div className="fixed inset-0 flex items-center justify-center z-50" style={{ background: 'rgba(0, 0, 0, 0.8)' }}>
                    <div className="card max-w-3xl w-full mx-4 max-h-[90vh] overflow-y-auto">
                        <div className="flex justify-between items-center mb-6">
                            <h2 className="text-2xl font-bold" style={{ color: 'var(--text-primary)' }}>
                                Review Application
                            </h2>
                            <button onClick={() => setSelectedApp(null)} style={{ color: 'var(--text-muted)' }}>
                                <XCircle className="w-6 h-6" />
                            </button>
                        </div>

                        <div className="space-y-4 mb-6">
                            <div className="grid grid-cols-2 gap-4">
                                <div>
                                    <label className="text-sm font-medium" style={{ color: 'var(--text-secondary)' }}>Student</label>
                                    <p style={{ color: 'var(--text-primary)' }}>{selectedApp.user.email}</p>
                                </div>
                                <div>
                                    <label className="text-sm font-medium" style={{ color: 'var(--text-secondary)' }}>Status</label>
                                    <div>{getStatusBadge(selectedApp.status)}</div>
                                </div>
                            </div>

                            <div>
                                <label className="text-sm font-medium" style={{ color: 'var(--text-secondary)' }}>University</label>
                                <p style={{ color: 'var(--text-primary)' }}>{selectedApp.university.name}</p>
                                <p className="text-sm" style={{ color: 'var(--text-muted)' }}>
                                    {selectedApp.university.city}, {selectedApp.university.country}
                                </p>
                            </div>

                            <div className="grid grid-cols-2 gap-4">
                                <div>
                                    <label className="text-sm font-medium" style={{ color: 'var(--text-secondary)' }}>Intended Major</label>
                                    <p style={{ color: 'var(--text-primary)' }}>{selectedApp.intended_major}</p>
                                </div>
                                <div>
                                    <label className="text-sm font-medium" style={{ color: 'var(--text-secondary)' }}>Start Term</label>
                                    <p style={{ color: 'var(--text-primary)' }}>{selectedApp.start_term}</p>
                                </div>
                            </div>

                            <div>
                                <label className="text-sm font-medium" style={{ color: 'var(--text-secondary)' }}>Funding Required</label>
                                <p style={{ color: 'var(--text-primary)' }}>{selectedApp.funding_required ? 'Yes' : 'No'}</p>
                            </div>

                            {selectedApp.additional_info && (
                                <div>
                                    <label className="text-sm font-medium" style={{ color: 'var(--text-secondary)' }}>Additional Information</label>
                                    <p style={{ color: 'var(--text-primary)' }}>{selectedApp.additional_info}</p>
                                </div>
                            )}

                            <div>
                                <label className="block text-sm font-medium mb-2" style={{ color: 'var(--text-secondary)' }}>Admin Notes</label>
                                <textarea
                                    value={adminNotes}
                                    onChange={(e) => setAdminNotes(e.target.value)}
                                    placeholder="Add notes about this application..."
                                    rows={3}
                                    className="w-full px-4 py-3 rounded-lg"
                                    style={{
                                        background: 'var(--bg-secondary)',
                                        border: '1px solid rgba(255, 255, 255, 0.1)',
                                        color: 'var(--text-primary)'
                                    }}
                                />
                            </div>

                            {selectedApp.status === 'submitted' && (
                                <div>
                                    <label className="block text-sm font-medium mb-2" style={{ color: 'var(--text-secondary)' }}>
                                        Rejection Reason (if rejecting)
                                    </label>
                                    <textarea
                                        value={rejectionReason}
                                        onChange={(e) => setRejectionReason(e.target.value)}
                                        placeholder="Provide reason for rejection..."
                                        rows={3}
                                        className="w-full px-4 py-3 rounded-lg"
                                        style={{
                                            background: 'var(--bg-secondary)',
                                            border: '1px solid rgba(255, 255, 255, 0.1)',
                                            color: 'var(--text-primary)'
                                        }}
                                    />
                                </div>
                            )}
                        </div>

                        {selectedApp.status === 'submitted' && (
                            <div className="flex gap-3">
                                <button
                                    onClick={() => handleReject(selectedApp.id)}
                                    disabled={actionLoading}
                                    className="btn-secondary flex-1 flex items-center justify-center gap-2"
                                    style={{ borderColor: 'var(--error)' }}
                                >
                                    <XCircle className="w-5 h-5" />
                                    Reject & Email
                                </button>
                                <button
                                    onClick={() => handleApprove(selectedApp.id)}
                                    disabled={actionLoading}
                                    className="btn-primary flex-1 flex items-center justify-center gap-2"
                                >
                                    <CheckCircle className="w-5 h-5" />
                                    Approve & Email
                                </button>
                            </div>
                        )}
                    </div>
                </div>
            )}
        </div>
    );
}
