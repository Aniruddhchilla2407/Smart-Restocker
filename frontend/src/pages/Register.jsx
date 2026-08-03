import { useState } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import client from '../api/client'
import { useAuth } from '../context/AuthContext'

export default function Register() {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState(null)
  const { login } = useAuth()
  const navigate = useNavigate()

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError(null)
    try {
      const res = await client.post('/auth/register', { email, password })
      login(res.data.access_token)
      navigate('/')
    } catch (err) {
      setError(err.response?.data?.detail || 'Registration failed.')
    }
  }

  return (
    <div className="max-w-sm mx-auto px-8 py-20">
      <h1 className="font-display font-700 text-2xl text-ink mb-6">Create account</h1>
      <form onSubmit={handleSubmit} className="space-y-4">
        <input
          type="email"
          placeholder="Email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          className="w-full bg-surface border border-border rounded-lg px-3 py-2 text-ink text-sm focus:outline-none focus:border-signal"
          required
        />
        <input
          type="password"
          placeholder="Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          className="w-full bg-surface border border-border rounded-lg px-3 py-2 text-ink text-sm focus:outline-none focus:border-signal"
          required
        />
        {error && <p className="text-danger text-sm">{error}</p>}
        <button
          type="submit"
          className="w-full bg-signal text-base font-medium text-sm px-4 py-2 rounded-lg hover:opacity-90 transition-opacity"
        >
          Register
        </button>
      </form>
      <p className="text-muted text-sm mt-4">
        Already have an account? <Link to="/login" className="text-signal">Log in</Link>
      </p>
    </div>
  )
}