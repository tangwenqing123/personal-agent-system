import { useParams, Link } from 'react-router-dom'
import { useBook } from '../hooks/useBooks'

export default function BookDetail() {
  const { id } = useParams()
  const bookId = Number(id)
  const { data: book, isLoading, error } = useBook(bookId)

  if (isLoading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="text-slate-400">加载中...</div>
      </div>
    )
  }

  if (error || !book) {
    return (
      <div className="space-y-6">
        <div className="flex items-center gap-4">
          <Link to="/books" className="text-slate-400 hover:text-white">← 返回</Link>
        </div>
        <div className="bg-background-light rounded-xl border border-lighter p-6 text-center">
          <p className="text-slate-400">书籍不存在或加载失败</p>
          <Link to="/books" className="text-primary hover:underline mt-2 inline-block">
            返回书籍列表
          </Link>
        </div>
      </div>
    )
  }

  const statusMap: Record<string, { label: string; color: string }> = {
    pending: { label: '待处理', color: 'bg-slate-500' },
    processing: { label: '处理中', color: 'bg-yellow-500' },
    completed: { label: '已完成', color: 'bg-green-500' },
    failed: { label: '失败', color: 'bg-red-500' },
  }

  const vectorStatusMap: Record<string, { label: string; color: string }> = {
    pending: { label: '待处理', color: 'bg-slate-500' },
    completed: { label: '已向量化', color: 'bg-green-500' },
    failed: { label: '失败', color: 'bg-red-500' },
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center gap-4">
        <Link to="/books" className="text-slate-400 hover:text-white">← 返回</Link>
        <h1 className="text-2xl font-bold text-white">书籍详情</h1>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Book Info */}
        <div className="bg-background-light rounded-xl border border-lighter p-6">
          <div className="h-48 bg-lighter rounded-lg flex items-center justify-center mb-4">
            <span className="text-8xl">📖</span>
          </div>
          <h2 className="text-xl font-semibold text-white">{book.title}</h2>
          <p className="text-slate-400 mt-1">{book.author || '未知作者'}</p>
          {book.isbn && (
            <p className="text-slate-500 text-sm mt-1">ISBN: {book.isbn}</p>
          )}
          {book.summary && (
            <p className="text-slate-500 text-sm mt-4 line-clamp-4">
              {book.summary}
            </p>
          )}
          <div className="mt-4 flex gap-2">
            <span className={`px-2 py-1 ${statusMap[book.status]?.color || 'bg-slate-500'} text-white text-xs rounded`}>
              {statusMap[book.status]?.label || book.status}
            </span>
            <span className={`px-2 py-1 ${vectorStatusMap[book.vector_status]?.color || 'bg-slate-500'} text-white text-xs rounded`}>
              {vectorStatusMap[book.vector_status]?.label || book.vector_status}
            </span>
          </div>
          {book.total_chapters && (
            <p className="text-slate-400 text-sm mt-4">
              章节数: {book.total_chapters}
            </p>
          )}
        </div>

        {/* Knowledge Elements */}
        <div className="lg:col-span-2 space-y-6">
          {/* 说明 */}
          <div className="bg-background-light rounded-xl border border-lighter p-6">
            <h3 className="text-lg font-semibold text-white mb-2">📚 知识元素</h3>
            <p className="text-slate-400 text-sm">
              这本书提取的知识元素将显示在这里。知识提取在书籍导入时自动完成。
            </p>
            <div className="mt-4 grid grid-cols-2 gap-4 text-center">
              <div className="bg-lighter rounded-lg p-3">
                <p className="text-2xl font-bold text-primary">-</p>
                <p className="text-slate-400 text-xs">术语</p>
              </div>
              <div className="bg-lighter rounded-lg p-3">
                <p className="text-2xl font-bold text-green-500">-</p>
                <p className="text-slate-400 text-xs">图式</p>
              </div>
              <div className="bg-lighter rounded-lg p-3">
                <p className="text-2xl font-bold text-purple-500">-</p>
                <p className="text-slate-400 text-xs">心智模型</p>
              </div>
              <div className="bg-lighter rounded-lg p-3">
                <p className="text-2xl font-bold text-orange-500">-</p>
                <p className="text-slate-400 text-xs">解释框架</p>
              </div>
            </div>
          </div>

          {/* Processing hint */}
          {book.status === 'processing' && (
            <div className="bg-yellow-500/10 rounded-xl border border-yellow-500/50 p-6">
              <h3 className="text-lg font-semibold text-yellow-500 mb-2">⏳ 正在处理</h3>
              <p className="text-slate-400 text-sm">
                书籍正在后台提取知识元素，请稍后再查看。
              </p>
            </div>
          )}

          {book.status === 'pending' && (
            <div className="bg-blue-500/10 rounded-xl border border-blue-500/50 p-6">
              <h3 className="text-lg font-semibold text-blue-500 mb-2">📥 待处理</h3>
              <p className="text-slate-400 text-sm">
                这本书尚未处理。可以在书籍列表中点击"处理"按钮开始提取知识。
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
