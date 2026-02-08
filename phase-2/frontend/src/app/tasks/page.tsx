'use client';

import React, { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/context/AuthContext';
import { apiClient } from '@/lib/api';
import TaskCard from '@/components/TaskCard/TaskCard';
import TaskForm from '@/components/TaskForm/TaskForm';
import EmptyState from '@/components/EmptyState/EmptyState';
import Navbar from '@/components/Navbar';

interface Task {
  id: number;
  title: string;
  description?: string;
  status: 'active' | 'completed';
  due_date?: string;
  created_at?: string;
  user_id: number;
}

const Page: React.FC = () => {
  const router = useRouter();
  const { user, loading: authLoading } = useAuth();
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [showForm, setShowForm] = useState(false);
  const [editingTask, setEditingTask] = useState<Task | null>(null);
  const [filter, setFilter] = useState<'all' | 'active' | 'completed'>('all');

  // Redirect to login if not authenticated
  useEffect(() => {
    if (!authLoading && !user) {
      router.push('/login');
    }
  }, [user, authLoading, router]);

  // Fetch tasks on component mount
  useEffect(() => {
    if (user) {
      fetchTasks();
    }
  }, [user]);

  const fetchTasks = async () => {
    try {
      setLoading(true);
      setError(null);

      if (!user) {
        throw new Error('User not authenticated');
      }

      // Fetch tasks from the backend API
      const data = await apiClient.getUserTasks(user.id);
      setTasks(data);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch tasks');
      console.error('Error fetching tasks:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleAddTask = () => {
    setEditingTask(null);
    setShowForm(true);
  };

  const handleEditTask = (task: Task) => {
    setEditingTask(task);
    setShowForm(true);
  };

  const handleSaveTask = async (taskData: Partial<Task>) => {
    try {
      if (!user) {
        throw new Error('User not authenticated');
      }

      if (editingTask) {
        // Update existing task
        const updatedTask = await apiClient.updateTask(user.id, editingTask.id, taskData);
        setTasks(tasks.map(t => t.id === editingTask.id ? updatedTask : t));
      } else {
        // Create new task
        const newTask = await apiClient.createTask(user.id, taskData);
        setTasks([...tasks, newTask]);
      }

      setShowForm(false);
      setEditingTask(null);
    } catch (err: any) {
      setError(err.message || 'Failed to save task');
      console.error('Error saving task:', err);
    }
  };

  const handleDeleteTask = async (taskId: number) => {
    try {
      if (!user) {
        throw new Error('User not authenticated');
      }

      await apiClient.deleteTask(user.id, taskId);
      setTasks(tasks.filter(task => task.id !== taskId));
    } catch (err: any) {
      setError(err.message || 'Failed to delete task');
      console.error('Error deleting task:', err);
    }
  };

  const handleToggleComplete = async (taskId: number, currentStatus: string) => {
    try {
      if (!user) {
        throw new Error('User not authenticated');
      }

      const newStatus = currentStatus === 'active' ? 'completed' : 'active';
      const updatedTask = await apiClient.updateTaskStatus(user.id, taskId, newStatus);

      setTasks(tasks.map(task =>
        task.id === taskId ? updatedTask : task
      ));
    } catch (err: any) {
      setError(err.message || 'Failed to update task status');
      console.error('Error updating task status:', err);
    }
  };

  const handleCancelForm = () => {
    setShowForm(false);
    setEditingTask(null);
  };

  const filteredTasks = tasks.filter(task => {
    if (filter === 'active') return task.status === 'active';
    if (filter === 'completed') return task.status === 'completed';
    return true;
  });

  if (authLoading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-[#FAFAFA] via-[#A8E6CF] to-[#B3D9FF] flex items-center justify-center">
        <div className="text-center">
          <div className="inline-block animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-[#A8E6CF]"></div>
          <p className="mt-4 text-gray-600">Loading...</p>
        </div>
      </div>
    );
  }

  if (!user) {
    // Show loading state while redirecting
    return (
      <div className="min-h-screen bg-gradient-to-br from-[#FAFAFA] via-[#A8E6CF] to-[#B3D9FF] flex items-center justify-center">
        <div className="text-center">
          <div className="inline-block animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-[#A8E6CF]"></div>
          <p className="mt-4 text-gray-600">Redirecting to login...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-[#FAFAFA] via-[#A8E6CF] to-[#B3D9FF]">
      <Navbar />
      <div className="max-w-4xl mx-auto py-8 px-4">
        <div className="flex justify-between items-center mb-8">
          <div>
            <h1 className="text-3xl font-bold text-gray-800">My Tasks</h1>
            <p className="text-gray-600 mt-1">
              {filteredTasks.length} {filteredTasks.length === 1 ? 'task' : 'tasks'} {filter !== 'all' ? `(${filter})` : ''}
            </p>
          </div>
          <button
            onClick={handleAddTask}
            className="bg-gradient-to-r from-[#A8E6CF] to-[#B3D9FF] hover:from-[#96D4B6] hover:to-[#9EC6E7] text-white font-medium py-3 px-5 rounded-xl shadow-md hover:shadow-lg transform hover:-translate-y-0.5 transition-all duration-300 flex items-center"
          >
            <svg
              className="w-5 h-5 mr-2"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
              xmlns="http://www.w3.org/2000/svg"
            >
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 6v6m0 0v6m0-6h6m-6 0H6"></path>
            </svg>
            Add Task
          </button>
        </div>

        {/* Filter buttons */}
        <div className="flex space-x-3 mb-6">
          <button
            onClick={() => setFilter('all')}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors duration-300 ${
              filter === 'all'
                ? 'bg-[#A8E6CF] text-white'
                : 'bg-white text-gray-700 hover:bg-gray-100'
            }`}
          >
            All
          </button>
          <button
            onClick={() => setFilter('active')}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors duration-300 ${
              filter === 'active'
                ? 'bg-[#A8E6CF] text-white'
                : 'bg-white text-gray-700 hover:bg-gray-100'
            }`}
          >
            Active
          </button>
          <button
            onClick={() => setFilter('completed')}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors duration-300 ${
              filter === 'completed'
                ? 'bg-[#A8E6CF] text-white'
                : 'bg-white text-gray-700 hover:bg-gray-100'
            }`}
          >
            Completed
          </button>
        </div>

        {error && (
          <div className="mb-6 p-4 bg-red-50 text-red-700 rounded-lg border border-red-200">
            {error}
          </div>
        )}

        {showForm ? (
          <div className="bg-white rounded-2xl shadow-xl p-6 sm:p-8 border border-gray-100 mb-8">
            <h2 className="text-xl font-bold text-gray-800 mb-6">
              {editingTask ? 'Edit Task' : 'Add New Task'}
            </h2>
            <TaskForm
              task={editingTask || undefined}
              onSave={handleSaveTask}
              onCancel={handleCancelForm}
            />
          </div>
        ) : null}

        {loading ? (
          <div className="flex justify-center items-center h-64">
            <div className="inline-block animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-[#A8E6CF]"></div>
          </div>
        ) : filteredTasks.length === 0 ? (
          <div className="bg-white rounded-2xl shadow-xl p-6 sm:p-8 border border-gray-100">
            <EmptyState onAddTask={handleAddTask} />
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-1 xl:grid-cols-2 gap-6">
            {filteredTasks.map(task => (
              <TaskCard
                key={task.id}
                task={task}
                onEdit={handleEditTask}
                onDelete={handleDeleteTask}
                onToggleComplete={handleToggleComplete}
              />
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default Page;