'use client';

import { useEffect, useState } from 'react';
import { api } from '@/lib/api';

interface Store {
  id: number;
  name: string;
  address: string;
  city: string;
  state: string;
  zip: string;
}

interface PickupSelectorProps {
  selectedStore: number | null;
  onStoreSelect: (storeId: number) => void;
}

export function PickupSelector({ selectedStore, onStoreSelect }: PickupSelectorProps) {
  const [stores, setStores] = useState<Store[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchStores() {
      try {
        const data = await api.get('/stores');
        setStores(data);
      } catch (error) {
        console.error('Failed to fetch stores:', error);
      } finally {
        setLoading(false);
      }
    }
    fetchStores();
  }, []);

  if (loading) {
    return <div className="text-sm text-gray-600">Loading stores...</div>;
  }

  return (
    <div>
      <label className="block text-sm font-semibold mb-2">
        Select Pickup Store:
      </label>
      <select
        value={selectedStore || ''}
        onChange={(e) => onStoreSelect(parseInt(e.target.value))}
        className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-amber-500"
        required
        aria-label="Select pickup store"
      >
        <option value="">Choose a store...</option>
        {stores.map((store) => (
          <option key={store.id} value={store.id}>
            {store.name} - {store.address}, {store.city}, {store.state} {store.zip}
          </option>
        ))}
      </select>
    </div>
  );
}

