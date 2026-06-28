export default function TopicSelection() {
  const selections = [
    { id: 1, title: '深度学习中的梯度下降算法详解', type: 'article', status: 'draft', priority: 1 },
    { id: 2, title: '神经网络可视化教程', type: 'video', status: 'approved', priority: 2 },
    { id: 3, title: 'Transformer架构图解', type: 'image', status: 'in_progress', priority: 3 },
  ]

  const statusMap: Record<string, { label: string; color: string }> = {
    draft: { label: '草稿', color: 'bg-slate-500' },
    approved: { label: '已审批', color: 'bg-blue-500' },
    in_progress: { label: '进行中', color: 'bg-yellow-500' },
    completed: { label: '已完成', color: 'bg-green-500' },
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold text-white">选题策划</h1>
        <button className="px-4 py-2 bg-primary text-white rounded-lg hover:bg-primary-dark">
          创建选题
        </button>
      </div>

      <div className="grid gap-4">
        {selections.map((sel) => (
          <div key={sel.id} className="bg-background-light rounded-xl border border-lighter p-6 flex items-center justify-between">
            <div>
              <h3 className="text-white font-medium">{sel.title}</h3>
              <div className="flex items-center gap-3 mt-2">
                <span className="text-slate-400 text-sm">{sel.type}</span>
                <span className={`px-2 py-0.5 rounded text-xs text-white ${statusMap[sel.status].color}`}>
                  {statusMap[sel.status].label}
                </span>
              </div>
            </div>
            <div className="flex gap-2">
              <button className="px-3 py-1.5 text-sm text-slate-300 hover:text-white border border-lighter rounded hover:border-primary">
                编辑
              </button>
              <button className="px-3 py-1.5 text-sm bg-primary text-white rounded hover:bg-primary-dark">
                审批
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
