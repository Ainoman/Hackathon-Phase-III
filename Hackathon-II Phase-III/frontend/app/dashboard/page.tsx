'use client';

import { useState, useEffect } from 'react';
import { useSession } from 'better-auth/react';
import { ProtectedRoute } from '@/components/auth/protected-route';
import { TaskList } from '@/components/tasks/task-list';
import { TaskForm } from '@/components/tasks/task-form';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { apiClient } from '@/lib/api';
import { Task } from '@/types';
import { Header } from '@/components/common/header';

export default function DashboardPage() {
  const { data: session } = useSession();
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);

  useEffect(() => {
    if (session?.user?.id) {
      fetchTasks();
    }
  }, [session]);

  const fetchTasks = async () => {
    if (!session?.user?.id) return;

    try {
      setLoading(true);
      const result = await apiClient.getTasks(session.user.id);

      if (result.data) {
        setTasks(result.data);
      }
    } catch (error) {
      console.error('Error fetching tasks:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleTaskCreated = (newTask: Task) => {
    setTasks(prev => [...prev, newTask]);
    setShowForm(false);
  };

  const handleTaskUpdated = (updatedTask: Task) => {
    setTasks(prev => prev.map(task => task.id === updatedTask.id ? updatedTask : task));
  };

  const handleTaskDeleted = (deletedTaskId: string) => {
    setTasks(prev => prev.filter(task => task.id !== deletedTaskId));
  };

  const handleTaskToggle = async (taskId: string) => {
    if (!session?.user?.id) return;

    try {
      const result = await apiClient.toggleTaskComplete(session.user.id, taskId);

      if (result.data) {
        setTasks(prev => prev.map(task =>
          task.id === taskId ? { ...task, completed: !task.completed } : task
        ));
      }
    } catch (error) {
      console.error('Error toggling task:', error);
    }
  };

  return (
    <ProtectedRoute>
      <Header />
      <div className="min-h-screen bg-gray-50 py-4 sm:py-8">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="mb-6 sm:mb-8">
            <h1 className="text-2xl sm:text-3xl font-bold text-gray-900">My Tasks</h1>
            <p className="mt-1 sm:mt-2 text-gray-600">Manage your todo list</p>
          </div>

          <Card>
            <CardHeader className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3 sm:gap-0">
              <CardTitle className="text-lg sm:text-xl">Your Tasks</CardTitle>
              <Button
                onClick={() => setShowForm(!showForm)}
                className="w-full sm:w-auto"
              >
                {showForm ? 'Cancel' : 'Add Task'}
              </Button>
            </CardHeader>
            <CardContent>
              {showForm && (
                <div className="mb-6">
                  <TaskForm
                    userId={session?.user?.id || ''}
                    onComplete={handleTaskCreated}
                    onCancel={() => setShowForm(false)}
                  />
                </div>
              )}

              {loading ? (
                <div className="flex justify-center py-8">
                  <div className="text-gray-500">Loading tasks...</div>
                </div>
              ) : tasks.length === 0 ? (
                <div className="text-center py-8">
                  <p className="text-gray-500">No tasks yet. Create your first task!</p>
                </div>
              ) : (
                <TaskList
                  tasks={tasks}
                  onTaskToggle={handleTaskToggle}
                  onTaskUpdate={handleTaskUpdated}
                  onTaskDelete={handleTaskDeleted}
                />
              )}
            </CardContent>
          </Card>
        </div>
      </div>
    </ProtectedRoute>
  );
}