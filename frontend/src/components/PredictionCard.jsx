import { useEffect, useState } from 'react'
import client from '../api/client'

export default function PredictionCard({ productId }) {
  const [prediction, setPrediction] = useState(null)
  const [notAvailable, setNotAvailable] = useState(false)

  useEffect(() => {
    client.get(`/predictions/${productId}`)
      .then((res) => setPrediction(res.data))
      .catch(() => setNotAvailable(true))
  }, [productId])

  return (
    <div className="bg-surface border border-border rounded-xl p-6">
      <h2 className="font-display font-600 text-sm text-muted uppercase tracking-wide mb-4">
        AI prediction
      </h2>

      {notAvailable && (
        <p className="text-muted text-sm italic">No prediction available yet.</p>
      )}

      {prediction && (
        <>
          <p className="font-display font-600 text-lg text-ink capitalize mb-1">
            {prediction.recommendation?.replace('_', ' ')}
          </p>
          <p className="text-sm text-muted font-mono">
            Drop probability: {(prediction.drop_probability * 100).toFixed(0)}%
          </p>
        </>
      )}
    </div>
  )
}