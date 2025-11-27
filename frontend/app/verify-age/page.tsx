'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import { AgeGate } from '@/components/AgeGate';

export default function VerifyAgePage() {
  const router = useRouter();
  const [verified, setVerified] = useState(false);

  const handleVerification = (isVerified: boolean) => {
    if (isVerified) {
      setVerified(true);
      // Store verification in session/localStorage
      sessionStorage.setItem('age_verified', 'true');
      router.push('/');
    }
  };

  if (verified) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <p className="text-xl mb-4">Age verified! Redirecting...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center">
      <AgeGate onVerify={handleVerification} />
    </div>
  );
}

