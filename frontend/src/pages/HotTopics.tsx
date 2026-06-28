import { useState, useEffect } from 'react'
import { topicsApi, HotTopic } from '@/services/topics'

export default function HotTopics() {
  const [topics, setTopics] = useState<HotTopic[]>([])
  const [loading, setLoading] = useState(false)
  const [lastRefresh, setLastRefresh] = useState<Date | null>(null)

  useEffect(() => {
    loadTopics()
  }, [])

  const loadTopics = async (showLoading = false) => {
    if (showLoading) {
      setLoading(true)
    }
    try {
      const response = await topicsApi.getHot({ page_size: 20 })
      setTopics(response.items)
      setLastRefresh(new Date())
    } catch (error) {
      console.error('加载热点失败:', error)
      // 使用默认数据
      setTopics([
        { id: 1, topic: 'GPT-5发布', heat_score: 9800, category: '大模型', trend: 'up', source: '知乎', created_at: '' },
        { id: 2, topic: 'Claude 4', heat_score: 8500, category: '大模型', trend: 'up', source: '知乎', created_at: '' },
        { id: 3, topic: 'AI Agent', heat_score: 7200, category: '应用', trend: 'up', source: '知乎', created_at: '' },
        { id: 4, topic: '多模态学习', heat_score: 6100, category: '技术', trend: 'stable', source: '知乎', created_at: '' },
        { id: 5, topic: 'RAG优化', heat_score: 5400, category: '技术', trend: 'down', source: '知乎', created_at: '' },
      ])
    } finally {
      setLoading(false)
    }
  }

  // 刷新热点
  const handleRefresh = async () => {
    await loadTopics(true)
  }

  // 格式化时间
  const formatTime = (date: Date | null) => {
    if (!date) return ''
    return date.toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
  }

  // 追踪话题
  const handleTrack = async (topic: HotTopic) => {
    try {
      await topicsApi.track({
        topic: topic.topic,
        source: topic.source
      })
      alert(`已将「${topic.topic}」添加到选题跟踪！`)
    } catch (error) {
      console.error('追踪话题失败:', error)
      alert('追踪失败，请重试')
    }
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-white">热点追踪</h1>
          {lastRefresh && (
            <p className="text-slate-400 text-sm mt-1">
              最后更新: {formatTime(lastRefresh)}
            </p>
          )}
        </div>
        <button
          onClick={handleRefresh}
          disabled={loading}
          className="px-4 py-2 bg-primary text-white rounded-lg hover:bg-primary-dark transition-colors disabled:opacity-50"
        >
          {loading ? '刷新中...' : '刷新热点'}
        </button>
      </div>

      <div className="bg-background-light rounded-xl border border-lighter overflow-hidden">
        <table className="w-full">
          <thead className="bg-lighter">
            <tr>
              <th className="text-left p-4 text-slate-400 font-medium">排名</th>
              <th className="text-left p-4 text-slate-400 font-medium">话题</th>
              <th className="text-left p-4 text-slate-400 font-medium">分类</th>
              <th className="text-left p-4 text-slate-400 font-medium">热度</th>
              <th className="text-left p-4 text-slate-400 font-medium">趋势</th>
              <th className="text-left p-4 text-slate-400 font-medium">操作</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-lighter">
            {topics.map((topic, index) => (
              <tr key={topic.id} className="hover:bg-lighter">
                <td className="p-4 text-slate-300">{index + 1}</td>
                <td className="p-4 text-white font-medium">{topic.topic}</td>
                <td className="p-4">
                  <span className="px-2 py-1 bg-lighter text-slate-300 text-sm rounded">
                    {topic.category || '未分类'}
                  </span>
                </td>
                <td className="p-4 text-orange-400">{topic.heat_score.toLocaleString()}</td>
                <td className="p-4">
                  <span className={`text-2xl ${
                    topic.trend === 'up' ? 'text-green-500' :
                    topic.trend === 'down' ? 'text-red-500' : 'text-slate-400'
                  }`}>
                    {topic.trend === 'up' ? '↑' : topic.trend === 'down' ? '↓' : '→'}
                  </span>
                </td>
                <td className="p-4">
                  <button
                    onClick={() => handleTrack(topic)}
                    className="px-3 py-1 text-sm bg-lighter text-slate-300 rounded hover:bg-primary hover:text-white transition-colors"
                  >
                    追踪
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}
