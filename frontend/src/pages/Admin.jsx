import { useEffect, useState } from 'react'
import client from '../api/client'
import NotificationHistory from '../components/NotificationHistory'

export default function Admin() {
  const [health, setHealth] = useState(null)

  useEffect(() => {
    client.get('/health/')
      .then((res) => setHealth(res.data))
      .catch(() => setHealth({ status: 'unreachable', database: 'unreachable' }))
  }, [])

  const ok = health?.status === 'ok'

  return (
    <div className="max-w-6xl mx-auto px-8 py-10 space-y-8">
      <div>
        <h1 className="font-display font-700 text-2xl text-ink mb-1">Admin</h1>
        <p className="text-muted text-sm">System health and notification log.</p>
      </div>

      <div className="bg-surface border border-border rounded-xl p-6 flex gap-8">
        <div>
          <p className="text-xs text-muted uppercase tracking-wide mb-1">API</p>
          <p className={`font-mono text-sm ${ok ? 'text-signal' : 'text-danger'}`}>
            {health?.status ?? 'checking…'}
          </p>
        </div>
        <div>
          <p className="text-xs text-muted uppercase tracking-wide mb-1">Database</p>
          <p className={`font-mono text-sm ${health?.database === 'connected' ? 'text-signal' : 'text-danger'}`}>
            {health?.database ?? 'checking…'}
          </p>
        </div>
      </div>

      <div>
        <h2 className="font-display font-600 text-sm text-muted uppercase tracking-wide mb-4">
          Recent notifications
        </h2>
        <NotificationHistory />
      </div>
    </div>
  )
}