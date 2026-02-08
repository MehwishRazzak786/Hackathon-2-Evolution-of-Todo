'use client';

import React from 'react';

const Page: React.FC = () => {
  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-[#FAFAFA] via-[#A8E6CF] to-[#B3D9FF] p-4">
      <div className="text-center">
        <h1 className="text-3xl font-bold text-gray-800 mb-4">Test Page</h1>
        <p className="text-gray-600">This page is working correctly!</p>
        <p className="text-sm text-gray-500 mt-2">Routes might be working</p>
      </div>
    </div>
  );
};

export default Page;