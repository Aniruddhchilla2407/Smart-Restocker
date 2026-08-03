import { useEffect, useState } from 'react'
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts'
import client from '../api/client'

export default function PriceChart({ productId }) {
  const [history, setHistory] = useState([])

  useEffect(() => {
    client.get(`/products/${productId}/history`)
      .then((res) => setHistory(res.data))
      .catch(() => setHistory([]))
  }, [productId])

  if (history.length === 0) {
    return <p className="text-muted text-sm">No price history yet — check back once tracking starts.</p>
  }

  return (
    <div className="h-64">
      <ResponsiveContainer width="100%" height="100%">
        <LineChart data={history}>
          <CartesianGrid strokeDasharray="3 3" stroke="#1E293B" />
          <XAxis dataKey="time" stroke="#64748B" fontSize={12} />
          <YAxis stroke="#64748B" fontSize={12} />
          <Tooltip
            contentStyle={{ background: '#131B2E', border: '1px solid #1E293B', borderRadius: 8 }}
            labelStyle={{ color: '#64748B' }}
            itemStyle={{ color: '#E2E8F0', fontFamily: 'JetBrains Mono' }}
          />
          <Line type="monotone" dataKey="price" stroke="#34D399" strokeWidth={2} dot={false} />
        </LineChart>
      </ResponsiveContainer>
    </div>
  )
}