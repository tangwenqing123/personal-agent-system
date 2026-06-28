import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { booksApi, Book, BookCreate } from '@/services/books'

interface Book {
  id: number
  title: string
  author: string
  cover_url: string
  status: string
}

export default function BookList() {
  const [books, setBooks] = useState<Book[]>([])
  const [showModal, setShowModal] = useState(false)
  const [loading, setLoading] = useState(false)
  const [formData, setFormData] = useState<BookCreate>({
    title: '',
    author: '',
    isbn: '',
    summary: '',
  })

  // 加载书籍列表
  useEffect(() => {
    loadBooks()
  }, [])

  const loadBooks = async () => {
    try {
      const response = await booksApi.list()
      setBooks(response.items)
    } catch (error) {
      console.error('加载书籍失败:', error)
    }
  }

  // 提交表单
  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!formData.title.trim()) return

    setLoading(true)
    try {
      await booksApi.create(formData)
      setShowModal(false)
      setFormData({ title: '', author: '', isbn: '', summary: '' })
      loadBooks() // 刷新列表
    } catch (error) {
      console.error('添加书籍失败:', error)
      alert('添加书籍失败，请重试')
    } finally {
      setLoading(false)
    }
  }

  const statusMap: Record<string, { label: string; color: string }> = {
    completed: { label: '已完成', color: 'bg-green-500' },
    processing: { label: '处理中', color: 'bg-yellow-500' },
    pending: { label: '待处理', color: 'bg-slate-500' },
    PENDING: { label: '待处理', color: 'bg-slate-500' },
    PROCESSING: { label: '处理中', color: 'bg-yellow-500' },
    COMPLETED: { label: '已完成', color: 'bg-green-500' },
    FAILED: { label: '失败', color: 'bg-red-500' },
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold text-white">知识库</h1>
        <button
          onClick={() => setShowModal(true)}
          className="px-4 py-2 bg-primary text-white rounded-lg hover:bg-primary-dark transition-colors"
        >
          添加书籍
        </button>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {books.map((book) => (
          <Link
            key={book.id}
            to={`/books/${book.id}`}
            className="bg-background-light rounded-xl border border-lighter overflow-hidden hover:border-primary transition-colors group"
          >
            <div className="h-40 bg-lighter flex items-center justify-center">
              <span className="text-6xl text-slate-600 group-hover:text-primary transition-colors">📖</span>
            </div>
            <div className="p-4">
              <h3 className="text-lg font-semibold text-white truncate">{book.title}</h3>
              <p className="text-slate-400 text-sm mt-1">{book.author || '未知作者'}</p>
              <div className="mt-3 flex items-center gap-2">
                <span className={`px-2 py-0.5 rounded text-xs text-white ${statusMap[book.status]?.color || 'bg-slate-500'}`}>
                  {statusMap[book.status]?.label || '待处理'}
                </span>
              </div>
            </div>
          </Link>
        ))}
      </div>

      {/* 添加书籍模态框 */}
      {showModal && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
          <div className="bg-background-light rounded-xl p-6 w-full max-w-md border border-lighter">
            <h2 className="text-xl font-bold text-white mb-4">添加书籍</h2>
            <form onSubmit={handleSubmit} className="space-y-4">
              <div>
                <label className="block text-slate-400 text-sm mb-1">书名 *</label>
                <input
                  type="text"
                  value={formData.title}
                  onChange={(e) => setFormData({ ...formData, title: e.target.value })}
                  className="w-full px-4 py-2 bg-lighter border border-lighter rounded-lg text-white focus:border-primary focus:outline-none"
                  placeholder="请输入书名"
                  required
                />
              </div>
              <div>
                <label className="block text-slate-400 text-sm mb-1">作者</label>
                <input
                  type="text"
                  value={formData.author}
                  onChange={(e) => setFormData({ ...formData, author: e.target.value })}
                  className="w-full px-4 py-2 bg-lighter border border-lighter rounded-lg text-white focus:border-primary focus:outline-none"
                  placeholder="请输入作者"
                />
              </div>
              <div>
                <label className="block text-slate-400 text-sm mb-1">ISBN</label>
                <input
                  type="text"
                  value={formData.isbn}
                  onChange={(e) => setFormData({ ...formData, isbn: e.target.value })}
                  className="w-full px-4 py-2 bg-lighter border border-lighter rounded-lg text-white focus:border-primary focus:outline-none"
                  placeholder="请输入ISBN"
                />
              </div>
              <div>
                <label className="block text-slate-400 text-sm mb-1">简介</label>
                <textarea
                  value={formData.summary}
                  onChange={(e) => setFormData({ ...formData, summary: e.target.value })}
                  className="w-full px-4 py-2 bg-lighter border border-lighter rounded-lg text-white focus:border-primary focus:outline-none resize-none"
                  rows={3}
                  placeholder="请输入书籍简介"
                />
              </div>
              <div className="flex gap-3 pt-2">
                <button
                  type="button"
                  onClick={() => setShowModal(false)}
                  className="flex-1 px-4 py-2 bg-lighter text-slate-300 rounded-lg hover:bg-lighter/80 transition-colors"
                >
                  取消
                </button>
                <button
                  type="submit"
                  disabled={loading || !formData.title.trim()}
                  className="flex-1 px-4 py-2 bg-primary text-white rounded-lg hover:bg-primary-dark transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  {loading ? '添加中...' : '添加'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  )
}
