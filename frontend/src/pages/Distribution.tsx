export default function Distribution() {
  const platforms = [
    { name: '微信公众号', icon: '💬', status: 'connected' },
    { name: '知乎', icon: '📰', status: 'connected' },
    { name: '微博', icon: '🌐', status: 'disconnected' },
    { name: 'B站', icon: '📺', status: 'disconnected' },
  ]

  const records = [
    { id: 1, title: '深度学习指南', platform: '微信公众号', status: 'success', time: '2小时前' },
    { id: 2, title: '神经网络图解', platform: '知乎', status: 'success', time: '5小时前' },
    { id: 3, title: 'AI教程', platform: '微博', status: 'failed', time: '1天前' },
  ]

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-white">分发管理</h1>

      {/* Platform Status */}
      <div className="bg-background-light rounded-xl border border-lighter p-6">
        <h2 className="text-lg font-semibold text-white mb-4">平台状态</h2>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          {platforms.map((p) => (
            <div key={p.name} className="p-4 bg-lighter rounded-lg text-center">
              <span className="text-3xl">{p.icon}</span>
              <p className="text-white mt-2">{p.name}</p>
              <span className={`text-xs px-2 py-0.5 rounded ${
                p.status === 'connected' ? 'bg-green-500' : 'bg-slate-500'
              } text-white`}>
                {p.status === 'connected' ? '已连接' : '未连接'}
              </span>
            </div>
          ))}
        </div>
      </div>

      {/* Distribution Records */}
      <div className="bg-background-light rounded-xl border border-lighter overflow-hidden">
        <div className="p-4 border-b border-lighter">
          <h2 className="text-lg font-semibold text-white">分发记录</h2>
        </div>
        <table className="w-full">
          <thead className="bg-lighter">
            <tr>
              <th className="text-left p-4 text-slate-400 font-medium">内容</th>
              <th className="text-left p-4 text-slate-400 font-medium">平台</th>
              <th className="text-left p-4 text-slate-400 font-medium">状态</th>
              <th className="text-left p-4 text-slate-400 font-medium">时间</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-lighter">
            {records.map((r) => (
              <tr key={r.id} className="hover:bg-lighter">
                <td className="p-4 text-white">{r.title}</td>
                <td className="p-4 text-slate-300">{r.platform}</td>
                <td className="p-4">
                  <span className={`px-2 py-0.5 rounded text-xs text-white ${
                    r.status === 'success' ? 'bg-green-500' : 'bg-red-500'
                  }`}>
                    {r.status === 'success' ? '成功' : '失败'}
                  </span>
                </td>
                <td className="p-4 text-slate-400">{r.time}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}
