'use client';
import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { Home, MessageSquare, Search, Lock, CheckSquare, LogOut } from 'lucide-react';
import { removeToken } from '@/lib/auth';

export default function DashboardLayout({ children }: { children: React.ReactNode }) {
    const router = useRouter();
    const [currentPath, setCurrentPath] = useState('');

    useEffect(() => {
        setCurrentPath(window.location.pathname);
    }, []);

    const handleLogout = () => {
        removeToken();
        router.push('/');
    };

    const navItems = [
        { href: '/dashboard', icon: Home, label: 'Overview' },
        { href: '/dashboard/counsellor', icon: MessageSquare, label: 'AI Counsellor' },
        { href: '/dashboard/universities', icon: Search, label: 'Universities' },
        { href: '/dashboard/lock', icon: Lock, label: 'Locked' },
        { href: '/dashboard/application', icon: CheckSquare, label: 'Application' },
    ];

    return (
        <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50">
            {/* Sidebar */}
            <aside className="fixed left-0 top-0 h-full w-64 bg-white border-r border-slate-200 shadow-sm">
                <div className="p-6">
                    <h1 className="text-2xl font-bold bg-gradient-to-r from-primary-600 to-secondary-600 bg-clip-text text-transparent">
                        AI Counsellor
                    </h1>
                </div>

                <nav className="px-4 space-y-2">
                    {navItems.map((item) => {
                        const Icon = item.icon;
                        const isActive = currentPath === item.href;
                        return (
                            <Link
                                key={item.href}
                                href={item.href}
                                className={`flex items-center gap-3 px-4 py-3 rounded-lg transition-all ${isActive
                                        ? 'bg-primary-100 text-primary-700 font-medium'
                                        : 'text-slate-600 hover:bg-slate-100'
                                    }`}
                            >
                                <Icon className="w-5 h-5" />
                                {item.label}
                            </Link>
                        );
                    })}
                </nav>

                <div className="absolute bottom-0 left-0 right-0 p-4">
                    <button
                        onClick={handleLogout}
                        className="w-full flex items-center gap-3 px-4 py-3 text-red-600 hover:bg-red-50 rounded-lg transition-all"
                    >
                        <LogOut className="w-5 h-5" />
                        Logout
                    </button>
                </div>
            </aside>

            {/* Main Content */}
            <main className="ml-64 p-8">
                {children}
            </main>
        </div>
    );
}
