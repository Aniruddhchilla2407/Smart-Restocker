import { useEffect, useState } from 'react'
import client from '../api/client'

export default function NotificationHistory() {
  const [notifications, setNotifications] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    client.get('/notifications/')
      .then((res) => setNotifications(res.data))
      .catch(() => setError('Could not load notifications.'))
      .finally(() => setLoading(false))
  }, [])

  if (loading) return <p className="text-muted text-sm">Loading…</p>
  if (error) return <p className="text-danger text-sm">{error}</p>

  if (notifications.length === 0) {
    return (
      <div className="border border-dashed border-border rounded-xl p-8 text-center">
        <p className="text-muted text-sm">No notifications sent yet.</p>
      </div>
    )
  }

  return (
    <div className="bg-surface border border-border rounded-xl divide-y divide-border">
      {notifications.map((n) => (
        <div key={n.id} className="p-4 flex justify-between items-center">
          <div>
            <p className="text-ink text-sm font-medium capitalize">{n.event_type.replace('_', ' ')}</p>
            <p className="text-muted text-sm mt-0.5">{n.message}</p>
          </div>
          <span className="text-xs text-muted font-mono whitespace-nowrap ml-4">
            {new Date(n.sent_at).toLocaleString()}
          </span>
        </div>
      ))}
    </div>
  )
}