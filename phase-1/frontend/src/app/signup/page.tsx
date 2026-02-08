'use client';

import React from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/context/AuthContext';
import AuthForm from '@/components/AuthForm';

const Page: React.FC = () => {
  const router = useRouter();
  const { user } = useAuth();

  // If user is already logged in, redirect to tasks page
  React.useEffect(() => {
    if (user) {
      router.push('/tasks');
    }
  }, [user, router]);

  const handleSignupSuccess = () => {
    // Redirect to tasks page after successful signup
    router.push('/tasks');
    router.refresh(); // Refresh to ensure the page updates properly
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-[#FAFAFA] via-[#A8E6CF] to-[#B3D9FF] p-4">
      <AuthForm isLogin={false} onSuccess={handleSignupSuccess} />
    </div>
  );
};

export default Page;