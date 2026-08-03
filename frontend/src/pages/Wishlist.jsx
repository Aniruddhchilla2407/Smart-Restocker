import { useEffect, useState } from 'react'
import client from '../api/client'
import ProductCard from '../components/ProductCard'

export default function Wishlist() {
  const [products, setProducts] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    client.get('/wishlist/')
      .then((res) => setProducts(res.data))
      .catch(() => setError('Could not load your wishlist.'))
      .finally(() => setLoading(false))
  }, [])

  return (
    <div className="max-w-6xl mx-auto px-8 py-10">
      <h1 className="font-display font-700 text-2xl text-ink mb-1">Wishlist</h1>
      <p className="text-muted text-sm mb-8">Products you're keeping an eye on.</p>

      {loading && <p className="text-muted text-sm">Loading…</p>}
      {error && <p className="text-danger text-sm">{error}</p>}

      {!loading && !error && products.length === 0 && (
        <div className="border border-dashed border-border rounded-xl p-10 text-center">
          <p className="text-ink font-medium">Your wishlist is empty.</p>
          <p className="text-muted text-sm mt-1">Add products from the dashboard to track them here.</p>
        </div>
      )}

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {products.map((p) => (
          <ProductCard key={p.id} product={p} />
        ))}
      </div>
    </div>
  )
}