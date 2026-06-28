import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { booksApi } from '@/services/books'

interface Book {
  id: number
  title: string
  author: string
  status: string
  created_at: string
}

export default function Dashboard() {
  const [books, setBooks] = useState<Book[]>([])
  const [loading, setLoading] = useState(true)
  const [totalTerms, setTotalTerms] = useState('-')
  const [totalHotTopics, setTotalHotTopics] = useState('-')

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    try {
      // 获取书籍列表
      const booksResponse = await booksApi.list({ page_size: 100 })
      setBooks(booksResponse.items)

      // 统计学习进度（已完成书籍数/总书籍数）
      const completedBooks = booksResponse.items.filter(
        (b: Book) => b.status === 'completed' || b.status === 'COMPLETED'
      ).length
      const progress = booksResponse.total > 0
        ? Math.round((completedBooks / booksResponse.total) * 100)
        : 0

      // 更新进度统计（暂时存这里）
      setTotalTerms(progress > 0 ? `${progress}%` : '0%')

    } catch (error) {
      console.error('加载数据失败:', error)
    } finally {
      setLoading(false)
    }
  }

  const recentBooks = books.slice(0, 5)

  const stats = [
    { label: '书籍总数', value: books.length.toString(), icon: '📚', color: 'bg-blue-500' },
    { label: '术语数量', value: totalTerms, icon: '📖', color: 'bg-green-500' },
    { label: '学习进度', value: totalTerms === '-' ? '-' : totalTerms, icon: '🎓', color: 'bg-purple-500' },
    { label: '今日热点', value: totalHotTopics, icon: '🔥', color: 'bg-orange-500' },
  ]

  const quickActions = [
    { label: '添加书籍', path: '/books', icon: '➕' },
    { label: '开始学习', path: '/learning', icon: '📖' },
    { label: '查看热点', path: '/topics', icon: '🔍' },
    { label: '创建内容', path: '/content', icon: '✍️' },
  ]

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="text-slate-400">加载中...</div>
      </div>
    )
  }

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-white">仪表盘</h1>

      {/* Stats */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {stats.map((stat) => (
          <div
            key={stat.label}
            className="bg-background-light rounded-xl p-5 border border-lighter"
          >
            <div className="flex items-center gap-4">
              <div className={`w-12 h-12 rounded-lg ${stat.color} flex items-center justify-center text-2xl`}>
                {stat.icon}
              </div>
              <div>
                <p className="text-slate-400 text-sm">{stat.label}</p>
                <p className="text-2xl font-bold text-white">{stat.value}</p>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Quick Actions */}
      <div>
        <h2 className="text-lg font-semibold text-white mb-4">快捷操作</h2>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          {quickActions.map((action) => (
            <Link
              key={action.path}
              to={action.path}
              className="flex flex-col items-center gap-2 p-4 bg-background-light rounded-xl border border-lighter hover:border-primary transition-colors"
            >
              <span className="text-3xl">{action.icon}</span>
              <span className="text-slate-300 text-sm">{action.label}</span>
            </Link>
          ))}
        </div>
      </div>

      {/* Recent Activity - 最近添加的书籍 */}
      <div>
        <h2 className="text-lg font-semibold text-white mb-4">最近添加的书籍</h2>
        {recentBooks.length > 0 ? (
          <div className="bg-background-light rounded-xl border border-lighter divide-y divide-lighter">
            {recentBooks.map((book) => (
              <Link
                key={book.id}
                to={`/books/${book.id}`}
                className="p-4 flex items-center gap-4 hover:bg-lighter transition-colors"
              >
                <span className="text-2xl">📚</span>
                <div>
                  <p className="text-white">{book.title}</p>
                  <p className="text-slate-400 text-sm">{book.author || '未知作者'}</p>
                </div>
              </Link>
            ))}
          </div>
        ) : (
          <div className="bg-background-light rounded-xl border border-lighter p-6 text-center">
            <p className="text-slate-400">暂无书籍</p>
            <Link to="/books" className="text-primary hover:underline mt-2 inline-block">
              添加第一本书
            </Link>
          </div>
        )}
      </div>
    </div>
  )
}
