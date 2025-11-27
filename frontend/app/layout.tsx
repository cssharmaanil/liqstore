import type { Metadata } from 'next'
import './globals.css'

export const metadata: Metadata = {
  title: 'CTLiquor - Premium Spirits & More',
  description: 'Your premium destination for fine spirits, wines, and beers',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}

