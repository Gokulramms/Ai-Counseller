'use client';
import Link from 'next/link';
import { ArrowRight, Brain, Target, Sparkles, GraduationCap, Globe, Zap, Shield, CheckCircle, Star } from 'lucide-react';
import { useState, useEffect } from 'react';

export default function LandingPage() {
    const [scrollY, setScrollY] = useState(0);

    useEffect(() => {
        const handleScroll = () => setScrollY(window.scrollY);
        window.addEventListener('scroll', handleScroll);
        return () => window.removeEventListener('scroll', handleScroll);
    }, []);

    return (
        <div style={{ background: 'var(--bg-primary)', minHeight: '100vh', position: 'relative', overflow: 'hidden' }}>
            {/* Animated Background */}
            <div className="absolute inset-0 overflow-hidden pointer-events-none">
                <div className="absolute w-96 h-96 rounded-full blur-3xl opacity-20 animate-float"
                    style={{ background: 'var(--gradient-cyan)', top: '10%', left: '10%' }} />
                <div className="absolute w-96 h-96 rounded-full blur-3xl opacity-20 animate-float-delayed"
                    style={{ background: 'var(--gradient-purple)', bottom: '10%', right: '10%' }} />
                <div className="absolute w-64 h-64 rounded-full blur-3xl opacity-10 animate-float-slow"
                    style={{ background: 'var(--gradient-pink)', top: '50%', right: '20%' }} />
            </div>

            {/* Hero Section */}
            <div className="container-custom py-20 relative z-10">
                <div className="text-center max-w-5xl mx-auto">
                    <div className="inline-flex items-center gap-2 px-6 py-3 rounded-full mb-8 animate-fade-in"
                        style={{ background: 'rgba(6, 182, 212, 0.1)', border: '1px solid var(--accent-cyan)' }}>
                        <Sparkles className="w-5 h-5 animate-pulse" style={{ color: 'var(--accent-cyan)' }} />
                        <span className="font-medium" style={{ color: 'var(--accent-cyan)' }}>
                            AI-Powered Study Abroad Guidance
                        </span>
                    </div>

                    <h1 className="text-7xl font-bold mb-6 animate-slide-up"
                        style={{
                            background: 'linear-gradient(135deg, var(--accent-cyan) 0%, var(--accent-purple) 50%, var(--accent-pink) 100%)',
                            WebkitBackgroundClip: 'text',
                            WebkitTextFillColor: 'transparent',
                            backgroundClip: 'text'
                        }}>
                        Your Personal AI Counsellor
                        <br />
                        for Study Abroad
                    </h1>

                    <p className="text-2xl mb-12 max-w-3xl mx-auto animate-fade-in-delayed"
                        style={{ color: 'var(--text-secondary)' }}>
                        Stop feeling overwhelmed. Get personalized guidance, smart recommendations,
                        and a clear path from confusion to your dream university.
                    </p>

                    <div className="flex gap-6 justify-center animate-fade-in-delayed-2">
                        <Link href="/auth/signup"
                            className="btn-primary text-lg px-10 py-5 flex items-center gap-3 transform hover:scale-105 transition-all shadow-2xl">
                            Get Started Free
                            <ArrowRight className="w-6 h-6" />
                        </Link>
                        <Link href="/auth/login"
                            className="btn-secondary text-lg px-10 py-5 transform hover:scale-105 transition-all">
                            Login
                        </Link>
                    </div>

                    {/* Social Proof */}
                    <div className="mt-16 flex items-center justify-center gap-12 animate-fade-in-delayed-3">
                        <div className="text-center">
                            <div className="text-4xl font-bold gradient-text">10K+</div>
                            <div className="text-sm" style={{ color: 'var(--text-muted)' }}>Students Helped</div>
                        </div>
                        <div className="text-center">
                            <div className="text-4xl font-bold gradient-text">500+</div>
                            <div className="text-sm" style={{ color: 'var(--text-muted)' }}>Universities</div>
                        </div>
                        <div className="text-center">
                            <div className="text-4xl font-bold gradient-text">95%</div>
                            <div className="text-sm" style={{ color: 'var(--text-muted)' }}>Success Rate</div>
                        </div>
                    </div>
                </div>
            </div>

            {/* Features Section */}
            <div className="container-custom py-20 relative z-10">
                <h2 className="text-5xl font-bold text-center mb-4 gradient-text">Why AI Counsellor?</h2>
                <p className="text-center text-xl mb-16" style={{ color: 'var(--text-secondary)' }}>
                    Intelligent features that guide you every step of the way
                </p>

                <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6">
                    <FeatureCard
                        icon={<Brain className="w-10 h-10" />}
                        title="AI-Powered Insights"
                        description="Get personalized analysis of your profile strengths and areas for improvement"
                        color="var(--accent-cyan)"
                    />
                    <FeatureCard
                        icon={<Target className="w-10 h-10" />}
                        title="Smart Recommendations"
                        description="Dream, Target, and Safe university categorization based on your profile"
                        color="var(--accent-purple)"
                    />
                    <FeatureCard
                        icon={<Globe className="w-10 h-10" />}
                        title="Global Universities"
                        description="Access thousands of universities worldwide with detailed information"
                        color="var(--accent-pink)"
                    />
                    <FeatureCard
                        icon={<Zap className="w-10 h-10" />}
                        title="Instant Applications"
                        description="Apply to multiple universities with a streamlined process"
                        color="var(--success)"
                    />
                </div>
            </div>

            {/* How It Works */}
            <div className="container-custom py-20 relative z-10">
                <div className="card p-16">
                    <h2 className="text-5xl font-bold text-center mb-4 gradient-text">Your Journey in 5 Steps</h2>
                    <p className="text-center text-xl mb-16" style={{ color: 'var(--text-secondary)' }}>
                        A clear, guided path to your dream university
                    </p>

                    <div className="max-w-4xl mx-auto space-y-6">
                        <StepCard number={1} title="Complete Your Profile"
                            description="Tell us about your academic background, goals, and budget" />
                        <StepCard number={2} title="Get AI Insights"
                            description="Receive personalized analysis and recommendations" />
                        <StepCard number={3} title="Discover Universities"
                            description="Browse and shortlist universities that match your profile" />
                        <StepCard number={4} title="Apply Instantly"
                            description="Submit applications with our streamlined process" />
                        <StepCard number={5} title="Track Progress"
                            description="Monitor your application status in real-time" />
                    </div>
                </div>
            </div>

            {/* CTA Section */}
            <div className="container-custom py-20 text-center relative z-10">
                <div className="card p-16 relative overflow-hidden">
                    <div className="absolute inset-0" style={{ background: 'var(--gradient-cyan)', opacity: 0.1 }} />
                    <div className="relative z-10">
                        <h2 className="text-5xl font-bold mb-6 text-white">Ready to Start Your Journey?</h2>
                        <p className="text-2xl mb-10 text-white opacity-90">
                            Join thousands of students making confident study abroad decisions
                        </p>
                        <Link href="/auth/signup"
                            className="inline-flex items-center gap-3 px-12 py-6 rounded-xl font-bold text-xl transition-all transform hover:scale-105 shadow-2xl"
                            style={{ background: 'white', color: 'var(--accent-cyan)' }}>
                            Get Started Now
                            <ArrowRight className="w-6 h-6" />
                        </Link>
                    </div>
                </div>
            </div>

            {/* Footer */}
            <div className="container-custom py-12 border-t relative z-10"
                style={{ borderColor: 'rgba(255, 255, 255, 0.1)' }}>
                <div className="flex justify-between items-center">
                    <div>
                        <div className="text-2xl font-bold gradient-text mb-2">AI Counsellor</div>
                        <p className="text-sm" style={{ color: 'var(--text-muted)' }}>
                            Your trusted partner for study abroad success
                        </p>
                    </div>
                    <Link href="/admin/login" className="text-sm hover:underline" style={{ color: 'var(--text-muted)' }}>
                        Admin Portal
                    </Link>
                </div>
            </div>

            <style jsx>{`
                @keyframes float {
                    0%, 100% { transform: translate(0, 0) rotate(0deg); }
                    33% { transform: translate(30px, -30px) rotate(120deg); }
                    66% { transform: translate(-20px, 20px) rotate(240deg); }
                }
                @keyframes float-delayed {
                    0%, 100% { transform: translate(0, 0) rotate(0deg); }
                    33% { transform: translate(-30px, 30px) rotate(-120deg); }
                    66% { transform: translate(20px, -20px) rotate(-240deg); }
                }
                @keyframes float-slow {
                    0%, 100% { transform: translate(0, 0); }
                    50% { transform: translate(20px, 20px); }
                }
                .animate-float {
                    animation: float 20s ease-in-out infinite;
                }
                .animate-float-delayed {
                    animation: float-delayed 25s ease-in-out infinite;
                }
                .animate-float-slow {
                    animation: float-slow 30s ease-in-out infinite;
                }
                @keyframes fade-in {
                    from { opacity: 0; transform: translateY(20px); }
                    to { opacity: 1; transform: translateY(0); }
                }
                @keyframes slide-up {
                    from { opacity: 0; transform: translateY(40px); }
                    to { opacity: 1; transform: translateY(0); }
                }
                .animate-fade-in {
                    animation: fade-in 0.8s ease-out;
                }
                .animate-fade-in-delayed {
                    animation: fade-in 0.8s ease-out 0.2s both;
                }
                .animate-fade-in-delayed-2 {
                    animation: fade-in 0.8s ease-out 0.4s both;
                }
                .animate-fade-in-delayed-3 {
                    animation: fade-in 0.8s ease-out 0.6s both;
                }
                .animate-slide-up {
                    animation: slide-up 1s ease-out;
                }
            `}</style>
        </div>
    );
}

function FeatureCard({ icon, title, description, color }: {
    icon: React.ReactNode;
    title: string;
    description: string;
    color: string;
}) {
    return (
        <div className="card p-8 hover:scale-105 transition-all duration-300 group cursor-pointer">
            <div className="mb-6 transform group-hover:scale-110 transition-transform" style={{ color }}>
                {icon}
            </div>
            <h3 className="text-2xl font-bold mb-3" style={{ color: 'var(--text-primary)' }}>{title}</h3>
            <p style={{ color: 'var(--text-secondary)' }}>{description}</p>
        </div>
    );
}

function StepCard({ number, title, description }: { number: number; title: string; description: string }) {
    return (
        <div className="flex gap-6 items-start p-8 rounded-2xl transition-all hover:scale-102 cursor-pointer group"
            style={{ background: 'var(--bg-secondary)', border: '1px solid rgba(255, 255, 255, 0.1)' }}>
            <div className="flex-shrink-0 w-16 h-16 rounded-2xl flex items-center justify-center text-white font-bold text-2xl transform group-hover:scale-110 transition-transform"
                style={{ background: 'var(--gradient-cyan)' }}>
                {number}
            </div>
            <div>
                <h3 className="text-2xl font-bold mb-2" style={{ color: 'var(--text-primary)' }}>{title}</h3>
                <p className="text-lg" style={{ color: 'var(--text-secondary)' }}>{description}</p>
            </div>
        </div>
    );
}
