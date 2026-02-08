'use client';

import React from 'react';
import { useAuth } from '@/context/AuthContext';
import { useRouter } from 'next/navigation';

const Navbar: React.FC = () => {
  const { user, logout } = useAuth();
  const router = useRouter();

  const handleLogout = () => {
    logout();
    router.push('/login');
    router.refresh();
  };

  return (
    <nav className="bg-white shadow-sm border-b border-gray-100 py-4 px-6">
      <div className="max-w-7xl mx-auto flex justify-between items-center">
        <div className="flex items-center space-x-2">
          <div className="w-8 h-8 rounded-lg bg-gradient-to-r from-[#A8E6CF] to-[#B3D9FF] flex items-center justify-center">
            <span className="text-white font-bold text-sm">T</span>
          </div>
          <h1 className="text-xl font-bold text-gray-800">Todo App</h1>
        </div>

        <div className="flex items-center space-x-4">
          {user ? (
            <>
              <span className="text-gray-600 hidden sm:block">
                Welcome, {user.email}
              </span>
              <button
                onClick={handleLogout}
                className="bg-gradient-to-r from-[#A8E6CF] to-[#B3D9FF] hover:from-[#96D4B6] hover:to-[#9EC6E7] text-white font-medium py-2 px-4 rounded-lg shadow-sm hover:shadow-md transition-all duration-300"
              >
                Logout
              </button>
            </>
          ) : (
            <div className="flex space-x-3">
              <a
                href="/login"
                className="text-gray-600 hover:text-[#A8E6CF] font-medium transition-colors duration-300"
              >
                Login
              </a>
              <a
                href="/signup"
                className="bg-gradient-to-r from-[#A8E6CF] to-[#B3D9FF] hover:from-[#96D4B6] hover:to-[#9EC6E7] text-white font-medium py-2 px-4 rounded-lg shadow-sm hover:shadow-md transition-all duration-300"
              >
                Sign Up
              </a>
            </div>
          )}
        </div>
      </div>
    </nav>
  );
};

export default Navbar;