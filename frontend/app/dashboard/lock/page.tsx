'use client';
import { useEffect, useState } from 'react';
import api from '@/lib/api';
import { Lock, CheckCircle } from 'lucide-react';

export default function LockPage() {
    const [locked, setLocked] = useState<any[]>([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetchLocked();
    }, []);

    const fetchLocked = async () => {
        try {
            const response = await api.get('/api/lock/list');
            setLocked(response.data);
        } catch (error) {
            console.error('Failed to fetch locked universities:', error);
        } finally {
            setLoading(false);
        }
    };

    if (loading) {
        return (
            <div className="flex items-center justify-center h-96">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
            </div>
        );
    }

    return (
        <div>
            <div className="mb-8">
                <h1 className="text-4xl font-bold mb-2">Locked Universities</h1>
                <p className="text-slate-600">Universities you've committed to applying</p>
            </div>

            {locked.length === 0 ? (
                <div className="card text-center py-12">
                    <Lock className="w-16 h-16 text-slate-300 mx-auto mb-4" />
                    <h3 className="text-xl font-semibold mb-2">No Locked Universities</h3>
                    <p className="text-slate-600 mb-6">
                        You haven't locked any universities yet.
                    </p>
                </div>
            ) : (
                <div className="grid md:grid-cols-2 gap-6">
                    {locked.map((item: any) => (
                        <div key={item.id} className="card">
                            <div className="flex items-start justify-between mb-4">
                                <div>
                                    <h3 className="text-xl font-semibold mb-1">{item.university.name}</h3>
                                    <p className="text-slate-600">{item.university.country}</p>
                                </div>
                                <CheckCircle className="w-6 h-6 text-green-600" />
                            </div>
                            <div className="bg-green-50 border border-green-200 rounded-lg p-4">
                                <p className="text-green-700 text-sm font-medium">
                                    ✓ Locked and ready
                                </p>
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}
