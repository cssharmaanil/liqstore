'use client';

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { Header } from '@/components/Header';
import { Footer } from '@/components/Footer';
import { api } from '@/lib/api';
import { getAuthToken } from '@/lib/auth';

export default function AccountPage() {
  const router = useRouter();
  const [user, setUser] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchUser() {
      const token = getAuthToken();
      if (!token) {
        router.push('/auth/login');
        return;
      }

      try {
        const data = await api.get('/users/me');
        setUser(data);
      } catch (error) {
        console.error('Failed to fetch user:', error);
        router.push('/auth/login');
      } finally {
        setLoading(false);
      }
    }
    fetchUser();
  }, [router]);

  if (loading) {
    return (
      <>
        <Header />
        <main className="min-h-screen bg-gray-50 py-8">
          <div className="container mx-auto px-4 text-center py-12">
            Loading...
          </div>
        </main>
        <Footer />
      </>
    );
  }

  return (
    <>
      <Header />
      <main className="min-h-screen bg-gray-50 py-8">
        <div className="container mx-auto px-4 max-w-4xl">
          <h1 className="text-4xl font-bold mb-8">My Account</h1>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="bg-white rounded-lg shadow-lg p-6">
              <h2 className="text-xl font-bold mb-4">Account Information</h2>
              <div className="space-y-2">
                <p><span className="font-semibold">Name:</span> {user?.name}</p>
                <p><span className="font-semibold">Email:</span> {user?.email}</p>
                <p><span className="font-semibold">Member Since:</span> {new Date(user?.created_at).toLocaleDateString()}</p>
              </div>
            </div>

            <div className="bg-white rounded-lg shadow-lg p-6">
              <h2 className="text-xl font-bold mb-4">Quick Actions</h2>
              <div className="space-y-2">
                {user?.role === 'admin' && (
                  <>
                    <Link
                      href="/admin"
                      className="block text-amber-900 hover:underline font-semibold"
                    >
                      🔧 Admin Dashboard
                    </Link>
                    <Link
                      href="/admin/products"
                      className="block text-amber-900 hover:underline font-semibold"
                    >
                      📦 Manage Products
                    </Link>
                    <Link
                      href="/admin/orders"
                      className="block text-amber-900 hover:underline font-semibold"
                    >
                      📋 Manage Orders
                    </Link>
                    <hr className="my-2" />
                  </>
                )}
                <Link
                  href="/account/orders"
                  className="block text-amber-900 hover:underline"
                >
                  View Orders
                </Link>
                <Link
                  href="/products"
                  className="block text-amber-900 hover:underline"
                >
                  Browse Products
                </Link>
                <Link
                  href="/cart"
                  className="block text-amber-900 hover:underline"
                >
                  Shopping Cart
                </Link>
              </div>
            </div>

            <div className="bg-white rounded-lg shadow-lg p-6">
              <h2 className="text-xl font-bold mb-4">Account Settings</h2>
              <button
                onClick={() => {
                  localStorage.removeItem('auth_token');
                  router.push('/auth/login');
                }}
                className="text-red-600 hover:text-red-800"
              >
                Logout
              </button>
            </div>
          </div>
        </div>
      </main>
      <Footer />
    </>
  );
}