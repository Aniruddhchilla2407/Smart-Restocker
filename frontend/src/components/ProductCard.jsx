import { Link } from 'react-router-dom'

export default function ProductCard({ product }) {
  const inStock = product.current_stock_status === 'in_stock'

  return (
    <Link
      to={`/products/${product.id}`}
      className="block bg-surface border border-border rounded-xl p-5 hover:border-signal/40 transition-colors"
    >
      <div className="flex justify-between items-start mb-4">
        <h3 className="font-display font-600 text-ink text-base leading-snug pr-2">
          {product.name}
        </h3>
        <span
          className={`text-xs font-medium px-2 py-1 rounded-full whitespace-nowrap ${
            inStock ? 'bg-signal/10 text-signal' : 'bg-danger/10 text-danger'
          }`}
        >
          {inStock ? 'In stock' : 'Out of stock'}
        </span>
      </div>

      <div className="flex items-baseline gap-2">
        <span className="font-mono text-2xl font-600 text-ink">
          ${product.current_price?.toFixed(2)}
        </span>
        <span className="text-xs text-muted font-mono">{product.currency}</span>
      </div>
    </Link>
  )
}