'use client';

import { useState } from 'react';

interface AgeGateProps {
  onVerify: (isVerified: boolean) => void;
}

export function AgeGate({ onVerify }: AgeGateProps) {
  const [date, setDate] = useState('');
  const [error, setError] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setError('');

    if (!date) {
      setError('Please enter your date of birth');
      return;
    }

    const birthDate = new Date(date);
    const today = new Date();
    let age = today.getFullYear() - birthDate.getFullYear();
    const monthDiff = today.getMonth() - birthDate.getMonth();

    if (monthDiff < 0 || (monthDiff === 0 && today.getDate() < birthDate.getDate())) {
      age--;
    }

    if (age >= 21) {
      onVerify(true);
    } else {
      setError('You must be 21 or older to access this site');
      onVerify(false);
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-2xl p-8 max-w-md w-full">
      <div className="text-center mb-6">
        <h1 className="text-3xl font-bold text-amber-900 mb-2">Age Verification</h1>
        <p className="text-gray-600">
          You must be 21 years or older to enter this site
        </p>
      </div>

      <form onSubmit={handleSubmit} className="space-y-4">
        <div>
          <label className="block text-sm font-semibold mb-2">
            Enter your date of birth:
          </label>
          <input
            type="date"
            value={date}
            onChange={(e) => setDate(e.target.value)}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-amber-500"
            required
            aria-label="Date of birth for age verification"
          />
        </div>

        {error && (
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">
            {error}
          </div>
        )}

        <button
          type="submit"
          className="w-full bg-amber-900 text-white px-6 py-3 rounded-lg font-semibold hover:bg-amber-800 transition"
        >
          Verify Age
        </button>
      </form>

      <p className="mt-6 text-xs text-gray-500 text-center">
        By entering this site, you agree to our Terms of Service and Privacy Policy.
        Please drink responsibly.
      </p>
    </div>
  );
}

