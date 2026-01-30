'use client';
import { useEffect, useState } from 'react';
import api from '@/lib/api';
import { CheckSquare, Square } from 'lucide-react';

export default function ApplicationPage() {
    const [todos, setTodos] = useState<any[]>([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetchTodos();
    }, []);

    const fetchTodos = async () => {
        try {
            const response = await api.get('/api/application/todos');
            setTodos(response.data);
        } catch (error) {
            console.error('Failed to fetch todos:', error);
        } finally {
            setLoading(false);
        }
    };

    const toggleTodo = async (todoId: number) => {
        try {
            await api.patch(`/api/application/todos/${todoId}/toggle`);
            fetchTodos();
        } catch (error) {
            console.error('Failed to toggle todo:', error);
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
                <h1 className="text-4xl font-bold mb-2">Application Tasks</h1>
                <p className="text-slate-600">Track your application progress</p>
            </div>

            {todos.length === 0 ? (
                <div className="card text-center py-12">
                    <CheckSquare className="w-16 h-16 text-slate-300 mx-auto mb-4" />
                    <h3 className="text-xl font-semibold mb-2">No Tasks Yet</h3>
                    <p className="text-slate-600">
                        Lock universities to generate application tasks
                    </p>
                </div>
            ) : (
                <div className="card">
                    <div className="space-y-3">
                        {todos.map((todo: any) => (
                            <div
                                key={todo.id}
                                onClick={() => toggleTodo(todo.id)}
                                className="flex items-center gap-3 p-4 border border-slate-200 rounded-lg hover:bg-slate-50 cursor-pointer transition-all"
                            >
                                {todo.completed ? (
                                    <CheckSquare className="w-5 h-5 text-green-600 flex-shrink-0" />
                                ) : (
                                    <Square className="w-5 h-5 text-slate-400 flex-shrink-0" />
                                )}
                                <div className="flex-1">
                                    <p className={`${todo.completed ? 'line-through text-slate-400' : 'text-slate-900'}`}>
                                        {todo.title}
                                    </p>
                                    {todo.description && (
                                        <p className="text-sm text-slate-500 mt-1">{todo.description}</p>
                                    )}
                                </div>
                            </div>
                        ))}
                    </div>
                </div>
            )}
        </div>
    );
}
