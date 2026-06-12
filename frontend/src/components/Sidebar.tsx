import { NavLink } from 'react-router-dom'
import { MessageSquare, Search, FlaskConical } from 'lucide-react'

const links = [
  { to: '/chat', label: 'Chat', icon: MessageSquare },
  { to: '/search', label: 'Materials Search', icon: Search },
  { to: '/predict', label: 'Property Prediction', icon: FlaskConical },
]

export default function Sidebar() {
  return (
    <aside className="w-56 bg-gray-900 border-r border-gray-800 flex flex-col shrink-0">
      <div className="p-4 border-b border-gray-800">
        <h1 className="text-sm font-semibold text-indigo-400 uppercase tracking-wider">
          MatSci Copilot
        </h1>
        <p className="text-xs text-gray-500 mt-1">Materials Discovery AI</p>
      </div>
      <nav className="flex-1 p-2">
        {links.map(({ to, label, icon: Icon }) => (
          <NavLink
            key={to}
            to={to}
            className={({ isActive }) =>
              `flex items-center gap-3 px-3 py-2 rounded-md text-sm mb-1 transition-colors ${
                isActive
                  ? 'bg-indigo-600 text-white'
                  : 'text-gray-400 hover:bg-gray-800 hover:text-gray-100'
              }`
            }
          >
            <Icon size={16} />
            {label}
          </NavLink>
        ))}
      </nav>
    </aside>
  )
}
