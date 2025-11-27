'use client';

import { useEffect, useState } from 'react';
import { useParams, useRouter } from 'next/navigation';
import Image from 'next/image';
import { Header } from '@/components/Header';
import { Footer } from '@/components/Footer';
import { PickupSelector } from '@/components/PickupSelector';
import { api } from '@/lib/api';

interface Product {
  id: number;
  name: string;
  description: string;
  price: number;
  image_url: string;
  category: string;
  in_stock: boolean;
  alcohol_content?: number;
  volume_ml?: number;
}

export default function ProductDetailPage() {
  const params = useParams();
  const router = useRouter();
  const [product, setProduct] = useState<Product | null>(null);
  const [loading, setLoading] = useState(true);
  const [quantity, setQuantity] = useState(1);
  const [selectedStore, setSelectedStore] = useState<number | null>(null);

  useEffect(() => {
    async function fetchProduct() {
      try {
        const data = await api.get(`/products/${params.id}`);
        setProduct(data);
      } catch (error) {
        console.error('Failed to fetch product:', error);
        router.push('/products');
      } finally {
        setLoading(false);
      }
    }
    if (params.id) {
      fetchProduct();
    }
  }, [params.id, router]);

  const addToCart = async () => {
    if (!product || !selectedStore) {
      alert('Please select a pickup store');
      return;
    }
    try {
      await api.post('/cart/add', {
        product_id: product.id,
        quantity,
        store_id: selectedStore,
      });
      router.push('/cart');
    } catch (error) {
      console.error('Failed to add to cart:', error);
      alert('Failed to add item to cart');
    }
  };

  if (loading) {
    return (
      <>
        <Header />
        <main className="min-h-screen bg-gray-50 py-8">
          <div className="container mx-auto px-4 text-center py-12">
            Loading product...
          </div>
        </main>
        <Footer />
      </>
    );
  }

  if (!product) {
    return null;
  }

  return (
    <>
      <Header />
      <main className="min-h-screen bg-gray-50 py-8">
        <div className="container mx-auto px-4">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8 bg-white rounded-lg shadow-lg p-8">
            {/* Product Image */}
            <div className="relative h-96 w-full">
              <Image
                src={product.image_url || '/images/placeholder.jpg'}
                alt={product.name}
                fill
                className="object-contain rounded-lg"
              />
            </div>

            {/* Product Details */}
            <div>
              <h1 className="text-4xl font-bold mb-4">{product.name}</h1>
              <p className="text-2xl font-semibold text-amber-900 mb-4">
                ${product.price.toFixed(2)}
              </p>
              <p className="text-gray-600 mb-6">{product.description}</p>
              
              {product.alcohol_content && (
                <p className="mb-2">
                  <span className="font-semibold">Alcohol Content:</span> {product.alcohol_content}%
                </p>
              )}
              {product.volume_ml && (
                <p className="mb-2">
                  <span className="font-semibold">Volume:</span> {product.volume_ml}ml
                </p>
              )}
              <p className="mb-2">
                <span className="font-semibold">Category:</span> {product.category}
              </p>
              <p className="mb-6">
                <span className="font-semibold">Status:</span>{' '}
                <span className={product.in_stock ? 'text-green-600' : 'text-red-600'}>
                  {product.in_stock ? 'In Stock' : 'Out of Stock'}
                </span>
              </p>

              {/* Pickup Store Selector */}
              <PickupSelector
                selectedStore={selectedStore}
                onStoreSelect={setSelectedStore}
              />

              {/* Quantity and Add to Cart */}
              <div className="mt-6 flex items-center gap-4">
                <label htmlFor="quantity-input" className="font-semibold">Quantity:</label>
                <input
                  id="quantity-input"
                  type="number"
                  min="1"
                  value={quantity}
                  onChange={(e) => setQuantity(parseInt(e.target.value) || 1)}
                  className="w-20 px-3 py-2 border border-gray-300 rounded-lg"
                  aria-label="Product quantity"
                />
                <button
                  onClick={addToCart}
                  disabled={!product.in_stock || !selectedStore}
                  className="flex-1 bg-amber-900 text-white px-6 py-3 rounded-lg font-semibold hover:bg-amber-800 disabled:bg-gray-400 disabled:cursor-not-allowed transition"
                >
                  Add to Cart
                </button>
              </div>
            </div>
          </div>
        </div>
      </main>
      <Footer />
    </>
  );
}

