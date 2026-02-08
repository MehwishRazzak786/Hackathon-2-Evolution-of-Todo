import React from 'react';

interface EmptyStateProps {
  onAddTask: () => void;
}

const EmptyState: React.FC<EmptyStateProps> = ({ onAddTask }) => {
  return (
    <div className="text-center py-12">
      <div className="mx-auto w-24 h-24 bg-gradient-to-br from-[#A8E6CF] to-[#B3D9FF] rounded-full flex items-center justify-center mb-6">
        <svg
          className="w-12 h-12 text-white"
          fill="none"
          stroke="currentColor"
          viewBox="0 0 24 24"
          xmlns="http://www.w3.org/2000/svg"
        >
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="1.5" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"></path>
        </svg>
      </div>
      <h3 className="text-xl font-semibold text-gray-800 mb-2">No tasks yet</h3>
      <p className="text-gray-600 mb-6 max-w-md mx-auto">
        Get started by creating your first task. Click the button below to add a new item to your list.
      </p>
      <button
        onClick={onAddTask}
        className="bg-gradient-to-r from-[#A8E6CF] to-[#B3D9FF] hover:from-[#96D4B6] hover:to-[#9EC6E7] text-white font-medium py-3 px-6 rounded-xl shadow-md hover:shadow-lg transform hover:-translate-y-0.5 transition-all duration-300"
      >
        Add Your First Task
      </button>
    </div>
  );
};

export default EmptyState;