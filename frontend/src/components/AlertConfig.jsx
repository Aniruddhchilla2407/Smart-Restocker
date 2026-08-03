import { useState } from 'react'
import client from '../api/client'

const alertOptions = [
  { value: 'any_drop', label: 'Any price drop' },
  { value: 'target_price', label: 'Target price' },
  { value: 'percent_drop', label: 'Percent drop' },
  { value: 'restock', label: 'Restock' },
]

export default function AlertConfig({ productId }) {
  const [alertType, setAlertType] = useState('any_drop')
  const [targetPrice, setTargetPrice] = useState('')
  const [status, setStatus] = useState(null)

  const handleSubmit = async () => {
    try {
      await client.post('/alerts/', {
        product_id: productId,
        alert_type: alertType,
        target_price: alertType === 'target_price' ? parseFloat(targetPrice) : null,
      })
      setStatus({ ok: true, message: 'Alert saved.' })
    } catch {
      setStatus({ ok: false, message: 'Could not save alert.' })
    }
  }

  return (
    <div className="bg-surface border border-border rounded-xl p-6">
      <h2 className="font-display font-600 text-sm text-muted uppercase tracking-wide mb-4">
        Set an alert
      </h2>

      <div className="flex flex-wrap gap-2 mb-4">
        {alertOptions.map((opt) => (
          <button
            key={opt.value}
            onClick={() => setAlertType(opt.value)}
            className={`text-sm px-3 py-1.5 rounded-full border transition-colors ${
              alertType === opt.value
                ? 'bg-signal/10 border-signal text-signal'
                : 'border-border text-muted hover:text-ink'
            }`}
          >
            {opt.label}
          </button>
        ))}
      </div>

      {alertType === 'target_price' && (
        <input
          type="number"
          placeholder="Target price"
          value={targetPrice}
          onChange={(e) => setTargetPrice(e.target.value)}
          className="w-full bg-base border border-border rounded-lg px-3 py-2 text-ink font-mono text-sm mb-4 focus:outline-none focus:border-signal"
        />
      )}

      <button
        onClick={handleSubmit}
        className="bg-signal text-base font-medium text-sm px-4 py-2 rounded-lg hover:opacity-90 transition-opacity"
      >
        Save alert
      </button>

      {status && (
        <p className={`text-sm mt-3 ${status.ok ? 'text-signal' : 'text-danger'}`}>
          {status.message}
        </p>
      )}
    </div>
  )
}