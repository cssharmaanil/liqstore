import Link from 'next/link';

export function Footer() {
  return (
    <footer className="bg-gray-900 text-white mt-auto">
      <div className="container mx-auto px-4 py-8">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
          <div>
            <h3 className="text-xl font-bold mb-4">CT Liquor </h3>
            <p className="text-gray-400">
              Your premium destination for fine spirits, wines, and beers.
            </p>
            <p className="text-gray-400">
              Monday - Saturday: 10:00 AM - 9:00 PM ET
            </p>
            <p className="text-gray-400"> address: 1205 Almeda Genoa RD, Houston, TX 77058</p>
            <p className="text-gray-400"> phone: (860) 347-2000</p>
           
          </div>
          <div>
            <h4 className="font-semibold mb-4">Quick Links</h4>
            <ul className="space-y-2 text-gray-400">
              <li>
                <Link href="/products" className="hover:text-white transition">
                  Products
                </Link>
              </li>
              <li>
                <Link href="/cart" className="hover:text-white transition">
                  Cart
                </Link>
              </li>
              <li>
                <Link href="/account" className="hover:text-white transition">
                  Account
                </Link>
              </li>
            </ul>
          </div>
          <div>
            <h4 className="font-semibold mb-4">Legal</h4>
            <ul className="space-y-2 text-gray-400">
              <li>
                <Link href="/terms" className="hover:text-white transition">
                  Terms of Service
                </Link>
              </li>
              <li>
                <Link href="/privacy" className="hover:text-white transition">
                  Privacy Policy
                </Link>
              </li>
              <li>
                <Link href="/age-verification" className="hover:text-white transition">
                  Age Verification
                </Link>
              </li>
            </ul>
          </div>
          <div>
            <h4 className="font-semibold mb-4">Contact</h4>
            <ul className="space-y-2 text-gray-400">
              <li>Email: support@liquorstore.com</li>
              <li>Phone: (555) 123-4567</li>
              <li>Hours: Mon-Sat 9AM-9PM</li>
            </ul>
          </div>
        </div>
        <div className="border-t border-gray-800 mt-8 pt-8 text-center text-gray-400">
          <p>&copy; {new Date().getFullYear()} Liquor Store. All rights reserved.</p>
          <p className="mt-2 text-sm">Must be 21+ to purchase. Drink responsibly.</p>
        </div>
      </div>
    </footer>
  );
}

