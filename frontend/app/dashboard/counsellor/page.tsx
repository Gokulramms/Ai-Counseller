'use client';
import { useState, useEffect, useRef } from 'react';
import api from '@/lib/api';
import { Send, Bot, User, Sparkles, Zap, Target, Plus, CheckCircle } from 'lucide-react';

interface Message {
    role: 'user' | 'assistant';
    content: string;
    actions?: any[];
    reasoning?: string;
}

export default function CounsellorPage() {
    const [messages, setMessages] = useState<Message[]>([
        {
            role: 'assistant',
            content: 'Hello! I\'m your AI counsellor. I can help you find universities, create shortlists, and guide your application journey. What would you like to explore today?'
        }
    ]);
    const [input, setInput] = useState('');
    const [loading, setLoading] = useState(false);
    const messagesEndRef = useRef<HTMLDivElement>(null);

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    };

    useEffect(() => {
        scrollToBottom();
    }, [messages]);

    const handleSend = async () => {
        if (!input.trim()) return;

        const userMessage: Message = { role: 'user', content: input };
        setMessages(prev => [...prev, userMessage]);
        setInput('');
        setLoading(true);

        try {
            const response = await api.post('/api/counsellor/chat', {
                message: input,
                conversation_history: messages.map(m => ({ role: m.role, content: m.content }))
            });

            setMessages(prev => [...prev, {
                role: 'assistant',
                content: response.data.ai_response || response.data.response,
                actions: response.data.actions_taken || [],
                reasoning: response.data.reasoning
            }]);
        } catch (error: any) {
            setMessages(prev => [...prev, {
                role: 'assistant',
                content: 'I\'m here to help! Could you rephrase your question? I can assist with university recommendations, shortlisting, and application guidance.'
            }]);
        } finally {
            setLoading(false);
        }
    };

    const quickActions = [
        { icon: Target, label: 'Find Universities', prompt: 'Help me find universities that match my profile' },
        { icon: Plus, label: 'Analyze Profile', prompt: 'Analyze my profile strengths and weaknesses' },
        { icon: CheckCircle, label: 'Next Steps', prompt: 'What should I do next in my application journey?' }
    ];

    return (
        <div style={{ background: 'var(--bg-primary)', minHeight: '100vh', padding: '2rem' }}>
            <div className="max-w-5xl mx-auto">
                {/* Header */}
                <div className="mb-6">
                    <div className="flex items-center gap-3 mb-2">
                        <div className="w-12 h-12 rounded-full flex items-center justify-center"
                            style={{ background: 'var(--gradient-cyan)' }}>
                            <Sparkles className="w-6 h-6 text-white" />
                        </div>
                        <div>
                            <h1 className="text-3xl font-bold gradient-text">AI Counsellor</h1>
                            <p style={{ color: 'var(--text-secondary)' }}>
                                Your intelligent guide for study abroad success
                            </p>
                        </div>
                    </div>
                </div>

                {/* Quick Actions */}
                {messages.length <= 1 && (
                    <div className="grid grid-cols-3 gap-4 mb-6">
                        {quickActions.map((action) => (
                            <button
                                key={action.label}
                                onClick={() => {
                                    setInput(action.prompt);
                                    setTimeout(() => handleSend(), 100);
                                }}
                                className="card p-4 hover:scale-105 transition-all text-left"
                            >
                                <action.icon className="w-6 h-6 mb-2" style={{ color: 'var(--accent-cyan)' }} />
                                <div className="font-medium" style={{ color: 'var(--text-primary)' }}>
                                    {action.label}
                                </div>
                            </button>
                        ))}
                    </div>
                )}

                {/* Chat Messages */}
                <div className="card h-[600px] flex flex-col">
                    <div className="flex-1 overflow-y-auto space-y-4 p-4">
                        {messages.map((msg, idx) => (
                            <div key={idx} className={`flex gap-3 ${msg.role === 'user' ? 'justify-end' : ''}`}>
                                {msg.role === 'assistant' && (
                                    <div className="w-10 h-10 rounded-full flex items-center justify-center flex-shrink-0"
                                        style={{ background: 'var(--gradient-cyan)' }}>
                                        <Bot className="w-6 h-6 text-white" />
                                    </div>
                                )}
                                <div className="max-w-2xl">
                                    <div className={`px-4 py-3 rounded-lg ${msg.role === 'user'
                                        ? 'user-message'
                                        : 'assistant-message'
                                        }`}
                                        style={msg.role === 'user'
                                            ? { background: 'var(--gradient-cyan)', color: 'white' }
                                            : { background: 'var(--bg-card)', color: 'var(--text-primary)', border: '1px solid rgba(255, 255, 255, 0.1)' }
                                        }>
                                        <div className="whitespace-pre-wrap">{msg.content}</div>

                                        {/* Show actions taken */}
                                        {msg.actions && msg.actions.length > 0 && (
                                            <div className="mt-3 pt-3 border-t" style={{ borderColor: 'rgba(255, 255, 255, 0.1)' }}>
                                                <div className="flex items-center gap-2 mb-2">
                                                    <Zap className="w-4 h-4" style={{ color: 'var(--accent-cyan)' }} />
                                                    <span className="text-sm font-medium">Actions Taken:</span>
                                                </div>
                                                {msg.actions.map((action, i) => (
                                                    <div key={i} className="text-sm opacity-90">
                                                        • {action.action}: {action.details}
                                                    </div>
                                                ))}
                                            </div>
                                        )}
                                    </div>

                                    {/* Show reasoning (debug mode) */}
                                    {msg.reasoning && false && (
                                        <div className="text-xs mt-1 opacity-50" style={{ color: 'var(--text-muted)' }}>
                                            Reasoning: {msg.reasoning}
                                        </div>
                                    )}
                                </div>
                                {msg.role === 'user' && (
                                    <div className="w-10 h-10 rounded-full flex items-center justify-center flex-shrink-0"
                                        style={{ background: 'var(--bg-card)', border: '1px solid rgba(255, 255, 255, 0.2)' }}>
                                        <User className="w-6 h-6" style={{ color: 'var(--accent-cyan)' }} />
                                    </div>
                                )}
                            </div>
                        ))}
                        {loading && (
                            <div className="flex gap-3">
                                <div className="w-10 h-10 rounded-full flex items-center justify-center"
                                    style={{ background: 'var(--gradient-cyan)' }}>
                                    <Bot className="w-6 h-6 text-white" />
                                </div>
                                <div className="px-4 py-3 rounded-lg"
                                    style={{ background: 'var(--bg-card)', border: '1px solid rgba(255, 255, 255, 0.1)' }}>
                                    <div className="flex gap-1">
                                        <div className="w-2 h-2 rounded-full animate-bounce" style={{ background: 'var(--accent-cyan)' }}></div>
                                        <div className="w-2 h-2 rounded-full animate-bounce" style={{ background: 'var(--accent-purple)', animationDelay: '0.1s' }}></div>
                                        <div className="w-2 h-2 rounded-full animate-bounce" style={{ background: 'var(--accent-pink)', animationDelay: '0.2s' }}></div>
                                    </div>
                                </div>
                            </div>
                        )}
                        <div ref={messagesEndRef} />
                    </div>

                    {/* Input */}
                    <div className="p-4 border-t" style={{ borderColor: 'rgba(255, 255, 255, 0.1)' }}>
                        <div className="flex gap-2">
                            <input
                                type="text"
                                value={input}
                                onChange={(e) => setInput(e.target.value)}
                                onKeyPress={(e) => e.key === 'Enter' && !e.shiftKey && handleSend()}
                                placeholder="Ask me anything about studying abroad..."
                                className="flex-1 px-4 py-3 rounded-lg"
                                style={{
                                    background: 'var(--bg-secondary)',
                                    border: '1px solid rgba(255, 255, 255, 0.1)',
                                    color: 'var(--text-primary)'
                                }}
                                disabled={loading}
                            />
                            <button
                                onClick={handleSend}
                                disabled={loading || !input.trim()}
                                className="btn-primary px-6 disabled:opacity-50 flex items-center gap-2"
                            >
                                <Send className="w-5 h-5" />
                            </button>
                        </div>
                        <p className="text-xs mt-2" style={{ color: 'var(--text-muted)' }}>
                            💡 Tip: I can shortlist universities, create tasks, and take actions for you!
                        </p>
                    </div>
                </div>
            </div>
        </div>
    );
}
