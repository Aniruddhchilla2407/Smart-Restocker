import { useEffect, useState } from 'react'
import { useParams, Link } from 'react-router-dom'
import client from '../api/client'
import PriceChart from '../components/PriceChart'
import PredictionCard from '../components/PredictionCard'
import AlertConfig from '../components/AlertConfig'

export default function ProductDetails() {
  const { id } = useParams()
  const [product, setProduct] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    client.get(`/products/${id}`)
      .then((res) => setProduct(res.data))
      .catch(() => setProduct(null))
      .finally(() => setLoading(false))
  }, [id])

  if (loading) return <p className="max-w-6xl mx-auto px-8 py-10 text-muted text-sm">Loading…</p>
  if (!product) {
    return (
      <div className="max-w-6xl mx-auto px-8 py-10">
        <p className="text-danger text-sm">Product not found.</p>
        <Link to="/" className="text-signal text-sm">← Back to dashboard</Link>
      </div>
    )
  }

  const inStock = product.current_stock_status === 'in_stock'

  return (
    <div className="max-w-6xl mx-auto px-8 py-10 space-y-8">
      <Link to="/" className="text-muted text-sm hover:text-ink transition-colors">← Dashboard</Link>

      <div className="flex justify-between items-start">
        <div>
          <h1 className="font-display font-700 text-2xl text-ink">{product.name}</h1>
          <div className="flex items-baseline gap-2 mt-2">
            <span className="font-mono text-3xl font-600 text-ink">
              ${product.current_price?.toFixed(2)}
            </span>
            <span className="text-xs text-muted font-mono">{product.currency}</span>
          </div>
        </div>
        <span
          className={`text-xs font-medium px-3 py-1.5 rounded-full ${
            inStock ? 'bg-signal/10 text-signal' : 'bg-danger/10 text-danger'
          }`}
        >
          {inStock ? 'In stock' : 'Out of stock'}
        </span>
      </div>

      <div className="bg-surface border border-border rounded-xl p-6">
        <h2 className="font-display font-600 text-sm text-muted uppercase tracking-wide mb-4">
          Price history
        </h2>
        <PriceChart productId={id} />
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <PredictionCard productId={id} />
        <AlertConfig productId={id} />
      </div>
    </div>
  )
}