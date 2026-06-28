import { NavLink } from 'react-router-dom'
import clsx from 'clsx'

const navItems = [
  { path: '/dashboard', label: '首页', icon: '🏠' },
  { path: '/books', label: '知识库', icon: '📚' },
  { path: '/learning', label: '学习中心', icon: '🎓' },
  { path: '/topics', label: '热点追踪', icon: '🔥' },
  { path: '/selection', label: '选题策划', icon: '📝' },
  { path: '/content', label: '内容创作', icon: '✍️' },
  { path: '/distribution', label: '分发管理', icon: '📤' },
  { path: '/feedback', label: '数据反馈', icon: '📊' },
]

export default function Sidebar() {
  return (
    <aside className="w-56 bg-background-light border-r border-lighter flex flex-col">
      <div className="h-14 flex items-center justify-center border-b border-lighter">
        <span className="text-xl font-bold text-primary">MindForge</span>
      </div>
      <nav className="flex-1 p-3 space-y-1">
        {navItems.map((item) => (
          <NavLink
            key={item.path}
            to={item.path}
            className={({ isActive }) =>
              clsx(
                'flex items-center gap-3 px-3 py-2 rounded-lg text-sm transition-colors',
                isActive
                  ? 'bg-primary text-white'
                  : 'text-slate-400 hover:text-white hover:bg-lighter'
              )
            }
          >
            <span>{item.icon}</span>
            <span>{item.label}</span>
          </NavLink>
        ))}
      </nav>
    </aside>
  )
}
