import { useEffect, useState } from 'react'
import client from '../api/client'
import ProductCard from '../components/ProductCard'

export default function Dashboard() {
  const [products, setProducts] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    client.get('/products/')
      .then((res) => setProducts(res.data))
      .catch(() => setError('Could not reach the API.'))
      .finally(() => setLoading(false))
  }, [])

  return (
    <div className="max-w-6xl mx-auto px-8 py-10">
      <div className="mb-8">
        <h1 className="font-display font-700 text-2xl text-ink">Tracked products</h1>
        <p className="text-muted text-sm mt-1">Live prices across your watchlist.</p>
      </div>

      {loading && <p className="text-muted text-sm">Loading products…</p>}
      {error && <p className="text-danger text-sm">{error}</p>}

      {!loading && !error && products.length === 0 && (
        <div className="border border-dashed border-border rounded-xl p-10 text-center">
          <p className="text-ink font-medium">No products tracked yet.</p>
          <p className="text-muted text-sm mt-1">Add a product to start watching its price.</p>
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