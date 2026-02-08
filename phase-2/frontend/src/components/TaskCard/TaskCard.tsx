'use client';

import React from 'react';
import { format } from 'date-fns';

interface Task {
  id: number;
  title: string;
  description?: string;
  status: 'active' | 'completed';
  due_date?: string;
  created_at?: string;
}

interface TaskCardProps {
  task: Task;
  onEdit: (task: Task) => void;
  onDelete: (taskId: number) => void;
  onToggleComplete: (taskId: number, currentStatus: string) => void;
}

const TaskCard: React.FC<TaskCardProps> = ({ task, onEdit, onDelete, onToggleComplete }) => {
  const handleDelete = () => {
    if (window.confirm('Are you sure you want to delete this task?')) {
      onDelete(task.id);
    }
  };

  const handleToggleComplete = () => {
    onToggleComplete(task.id, task.status);
  };

  return (
    <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100 hover:shadow-md transition-all duration-300 transform hover:-translate-y-0.5 group">
      <div className="flex items-start justify-between">
        <div className="flex-1 min-w-0">
          <div className="flex items-center mb-2">
            <button
              onClick={handleToggleComplete}
              className={`w-5 h-5 flex items-center justify-center rounded-full border mr-3 flex-shrink-0 ${
                task.status === 'completed'
                  ? 'bg-green-100 border-green-500'
                  : 'border-gray-300 hover:border-gray-400'
              }`}
              aria-label={task.status === 'completed' ? 'Mark as active' : 'Mark as complete'}
            >
              {task.status === 'completed' && (
                <svg
                  className="w-3 h-3 text-green-600"
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                  xmlns="http://www.w3.org/2000/svg"
                >
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="3" d="M5 13l4 4L19 7"></path>
                </svg>
              )}
            </button>
            <h3
              className={`font-medium truncate ${
                task.status === 'completed' ? 'text-gray-400 line-through' : 'text-gray-800'
              }`}
            >
              {task.title}
            </h3>
          </div>

          {task.description && (
            <p className={`text-gray-600 text-sm mb-3 ml-8 ${task.status === 'completed' ? 'line-through' : ''}`}>
              {task.description.length > 100
                ? `${task.description.substring(0, 100)}...`
                : task.description}
            </p>
          )}

          <div className="flex items-center text-xs text-gray-500 ml-8">
            {task.due_date && (
              <span className="mr-3">
                Due: {format(new Date(task.due_date), 'MMM dd, yyyy')}
              </span>
            )}
            {task.created_at && (
              <span>
                Created: {format(new Date(task.created_at), 'MMM dd')}
              </span>
            )}
          </div>
        </div>

        <div className="flex space-x-2 opacity-0 group-hover:opacity-100 transition-opacity duration-300">
          <button
            onClick={() => onEdit(task)}
            className="p-2 rounded-lg bg-[#F5F5DC] hover:bg-[#E8E8D3] text-gray-700 hover:text-gray-900 transition-colors duration-200"
            aria-label="Edit task"
          >
            <svg
              className="w-4 h-4"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
              xmlns="http://www.w3.org/2000/svg"
            >
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"></path>
            </svg>
          </button>
          <button
            onClick={handleDelete}
            className="p-2 rounded-lg bg-[#F5F5DC] hover:bg-[#FFE0B3] text-gray-700 hover:text-red-600 transition-colors duration-200"
            aria-label="Delete task"
          >
            <svg
              className="w-4 h-4"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
              xmlns="http://www.w3.org/2000/svg"
            >
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path>
            </svg>
          </button>
        </div>
      </div>

      <div className="mt-4 pt-4 border-t border-gray-50 flex justify-between items-center">
        <span
          className={`px-3 py-1 rounded-full text-xs font-medium ${
            task.status === 'completed'
              ? 'bg-green-100 text-green-800'
              : 'bg-blue-100 text-blue-800'
          }`}
        >
          {task.status === 'completed' ? 'Completed' : 'Active'}
        </span>
      </div>
    </div>
  );
};

export default TaskCard;