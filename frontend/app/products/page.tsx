'use client';

import { Suspense } from 'react';
import { Header } from '@/components/Header';
import { Footer } from '@/components/Footer';
import { ProductsContent } from './ProductsContent';

export default function ProductsPage() {
  return (
    <>
      <Header />
      <main className="min-h-screen bg-gray-50 py-8">
        <div className="container mx-auto px-4">
          <h1 className="text-4xl font-bold mb-8">All Products</h1>
          <Suspense fallback={<div className="text-center py-12">Loading products...</div>}>
            <ProductsContent />
          </Suspense>
        </div>
      </main>
      <Footer />
    </>
  );
}