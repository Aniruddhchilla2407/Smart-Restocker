import { NavLink } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

const links = [
  { to: '/', label: 'Dashboard' },
  { to: '/wishlist', label: 'Wishlist' },
  { to: '/analytics', label: 'Analytics' },
  { to: '/admin', label: 'Admin' },
]

export default function Navbar() {
  const { user, logout } = useAuth()

  return (
    <nav className="bg-surface border-b border-border px-8 py-4 flex items-center justify-between sticky top-0 z-10">
      <div className="flex items-center gap-10">
        <span className="font-display font-700 text-lg tracking-tight text-ink">
          Price<span className="text-signal">Watch</span>
        </span>
        <div className="flex gap-6">
          {links.map((link) => (
            <NavLink
              key={link.to}
              to={link.to}
              end={link.to === '/'}
              className={({ isActive }) =>
                `text-sm font-medium transition-colors ${
                  isActive ? 'text-ink' : 'text-muted hover:text-ink'
                }`
              }
            >
              {link.label}
            </NavLink>
          ))}
        </div>
      </div>

      <div className="text-sm">
        {user ? (
          <div className="flex items-center gap-4">
            <span className="text-muted">{user.email}</span>
            <button onClick={logout} className="text-signal hover:opacity-80">
              Log out
            </button>
          </div>
        ) : (
          <NavLink to="/login" className="text-signal hover:opacity-80">
            Log in
          </NavLink>
        )}
      </div>
    </nav>
  )
}