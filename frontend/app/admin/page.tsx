'use client';

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { Header } from '@/components/Header';
import { Footer } from '@/components/Footer';
import { api } from '@/lib/api';
import { getAuthToken } from '@/lib/auth';

export default function AdminDashboardPage() {
  const router = useRouter();
  const [stats, setStats] = useState({
    total_products: 0,
    total_orders: 0,
    total_revenue: 0,
    pending_orders: 0,
  });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchStats() {
      const token = getAuthToken();
      if (!token) {
        router.push('/auth/login');
        return;
      }

      try {
        const data = await api.get('/admin/stats');
        setStats(data);
      } catch (error) {
        console.error('Failed to fetch stats:', error);
        // Check if user is admin
        router.push('/account');
      } finally {
        setLoading(false);
      }
    }
    fetchStats();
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
        <div className="container mx-auto px-4">
          <h1 className="text-4xl font-bold mb-8">Admin Dashboard</h1>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
            <div className="bg-white rounded-lg shadow-lg p-6">
              <h3 className="text-gray-600 text-sm mb-2">Total Products</h3>
              <p className="text-3xl font-bold text-amber-900">{stats.total_products}</p>
            </div>
            <div className="bg-white rounded-lg shadow-lg p-6">
              <h3 className="text-gray-600 text-sm mb-2">Total Orders</h3>
              <p className="text-3xl font-bold text-amber-900">{stats.total_orders}</p>
            </div>
            <div className="bg-white rounded-lg shadow-lg p-6">
              <h3 className="text-gray-600 text-sm mb-2">Total Revenue</h3>
              <p className="text-3xl font-bold text-amber-900">${stats.total_revenue.toFixed(2)}</p>
            </div>
            <div className="bg-white rounded-lg shadow-lg p-6">
              <h3 className="text-gray-600 text-sm mb-2">Pending Orders</h3>
              <p className="text-3xl font-bold text-amber-900">{stats.pending_orders}</p>
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <Link
              href="/admin/products"
              className="bg-white rounded-lg shadow-lg p-6 hover:shadow-xl transition"
            >
              <h2 className="text-2xl font-bold mb-2">Manage Products</h2>
              <p className="text-gray-600">Add, edit, or remove products</p>
            </Link>
            <Link
              href="/admin/orders"
              className="bg-white rounded-lg shadow-lg p-6 hover:shadow-xl transition"
            >
              <h2 className="text-2xl font-bold mb-2">Manage Orders</h2>
              <p className="text-gray-600">View and update order status</p>
            </Link>
          </div>
        </div>
      </main>
      <Footer />
    </>
  );
}

