'use client';

import { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { apiClient } from '@/lib/api';

export default function Home() {
  const router = useRouter();

  useEffect(() => {
    const redirectBasedOnAuth = () => {
      const token = apiClient.getToken();
      if (token) {
        // If user is authenticated, redirect to tasks page
        router.push('/tasks');
      } else {
        // If user is not authenticated, redirect to login page
        router.push('/login');
      }
    };

    redirectBasedOnAuth();
  }, [router]);

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-[#FAFAFA] via-[#A8E6CF] to-[#B3D9FF]">
      <div className="text-center">
        <div className="inline-block animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-[#A8E6CF]"></div>
        <p className="mt-4 text-gray-600">Redirecting...</p>
      </div>
    </div>
  );
}
