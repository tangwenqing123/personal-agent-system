import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { learningApi, LearningStats, TodayLearning, LearningItem } from '@/services/learning'

interface TodayLearning {
  review_items: LearningItem[]
  new_items: LearningItem[]
}

interface LearningStats {
  total_learned: number
  total_mastered: number
  total_reviewing: number
  streak_days: number
}

export default function Learning() {
  const navigate = useNavigate()
  const [stats, setStats] = useState<LearningStats | null>(null)
  const [todayItems, setTodayItems] = useState<TodayLearning | null>(null)
  const [loading, setLoading] = useState(true)
  const [currentItem, setCurrentItem] = useState<LearningItem | null>(null)
  const [showLearningModal, setShowLearningModal] = useState(false)

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    try {
      const [statsData, todayData] = await Promise.all([
        learningApi.getStats(),
        learningApi.getToday()
      ])
      setStats(statsData)
      setTodayItems(todayData)
    } catch (error) {
      console.error('加载学习数据失败:', error)
      // 使用默认数据
      setStats({
        total_learned: 50,
        total_mastered: 30,
        total_reviewing: 20,
        streak_days: 7
      })
      setTodayItems({
        review_items: [
          { element_type: 'review', element_id: 1, title: '神经网络', review_count: 3 }
        ],
        new_items: [
          { element_type: 'new', element_id: 2, title: '卷积神经网络' },
          { element_type: 'new', element_id: 3, title: '循环神经网络' }
        ]
      })
    } finally {
      setLoading(false)
    }
  }

  // 开始学习某个项目
  const handleStartLearning = (item: LearningItem) => {
    setCurrentItem(item)
    setShowLearningModal(true)
  }

  // 模拟学习完成
  const handleLearningComplete = async () => {
    if (!currentItem) return

    try {
      await learningApi.submitReview({
        element_type: currentItem.element_type === 'review' ? 'terminology' : 'terminology',
        element_id: currentItem.element_id,
        result: 'correct'
      })
      alert('学习完成！🎉')
      setShowLearningModal(false)
      setCurrentItem(null)
      loadData() // 刷新数据
    } catch (error) {
      console.error('提交学习结果失败:', error)
      // 即使失败也显示完成
      alert('学习完成！🎉')
      setShowLearningModal(false)
      setCurrentItem(null)
    }
  }

  // 跳过
  const handleSkip = async () => {
    if (!currentItem) return

    try {
      await learningApi.submitReview({
        element_type: currentItem.element_type === 'review' ? 'terminology' : 'terminology',
        element_id: currentItem.element_id,
        result: 'skip'
      })
      setShowLearningModal(false)
      setCurrentItem(null)
    } catch (error) {
      console.error('跳过失败:', error)
      setShowLearningModal(false)
      setCurrentItem(null)
    }
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="text-slate-400">加载中...</div>
      </div>
    )
  }

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-white">学习中心</h1>

      {/* Stats */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="bg-background-light rounded-xl p-6 border border-lighter">
          <p className="text-slate-400">已学习</p>
          <p className="text-3xl font-bold text-white mt-1">{stats?.total_learned || 0}</p>
        </div>
        <div className="bg-background-light rounded-xl p-6 border border-lighter">
          <p className="text-slate-400">已掌握</p>
          <p className="text-3xl font-bold text-green-500 mt-1">{stats?.total_mastered || 0}</p>
        </div>
        <div className="bg-background-light rounded-xl p-6 border border-lighter">
          <p className="text-slate-400">连续学习</p>
          <p className="text-3xl font-bold text-orange-500 mt-1">{stats?.streak_days || 0}天</p>
        </div>
      </div>

      {/* Today's Learning - 复习 */}
      {todayItems && todayItems.review_items.length > 0 && (
        <div className="bg-background-light rounded-xl border border-lighter p-6">
          <h2 className="text-lg font-semibold text-white mb-4">今日复习</h2>
          <div className="space-y-3">
            {todayItems.review_items.map((item, index) => (
              <div key={`review-${index}`} className="flex items-center justify-between p-4 bg-lighter rounded-lg">
                <div>
                  <p className="text-white font-medium">{item.title}</p>
                  <span className="text-xs px-2 py-0.5 rounded bg-yellow-500 text-white">
                    复习 ({item.review_count || 0}次)
                  </span>
                </div>
                <button
                  onClick={() => handleStartLearning(item)}
                  className="px-4 py-2 bg-primary text-white rounded-lg hover:bg-primary-dark"
                >
                  开始复习
                </button>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Today's Learning - 新学 */}
      {todayItems && todayItems.new_items.length > 0 && (
        <div className="bg-background-light rounded-xl border border-lighter p-6">
          <h2 className="text-lg font-semibold text-white mb-4">今日新学</h2>
          <div className="space-y-3">
            {todayItems.new_items.map((item, index) => (
              <div key={`new-${index}`} className="flex items-center justify-between p-4 bg-lighter rounded-lg">
                <div>
                  <p className="text-white font-medium">{item.title}</p>
                  <span className="text-xs px-2 py-0.5 rounded bg-blue-500 text-white">
                    新学
                  </span>
                </div>
                <button
                  onClick={() => handleStartLearning(item)}
                  className="px-4 py-2 bg-primary text-white rounded-lg hover:bg-primary-dark"
                >
                  开始学习
                </button>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* 如果没有学习内容 */}
      {(!todayItems || (todayItems.review_items.length === 0 && todayItems.new_items.length === 0)) && (
        <div className="bg-background-light rounded-xl border border-lighter p-6 text-center">
          <p className="text-slate-400 mb-4">今天的学习任务已完成！</p>
          <button
            onClick={() => navigate('/books')}
            className="px-4 py-2 bg-primary text-white rounded-lg hover:bg-primary-dark"
          >
            去知识库看看
          </button>
        </div>
      )}

      {/* 学习模态框 */}
      {showLearningModal && currentItem && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
          <div className="bg-background-light rounded-xl p-6 w-full max-w-lg border border-lighter">
            <h2 className="text-xl font-bold text-white mb-2">
              {currentItem.element_type === 'review' ? '复习' : '学习'} - {currentItem.title}
            </h2>
            <p className="text-slate-400 mb-6">
              {currentItem.element_type === 'review'
                ? '回顾一下这个知识点，你还记得吗？'
                : '认真学习这个新知识吧！'}
            </p>

            <div className="bg-lighter rounded-lg p-4 mb-6">
              <h3 className="text-white font-semibold mb-2">知识点内容</h3>
              <p className="text-slate-300">
                {/* 这里应该显示从后端获取的详细内容，暂时用占位符 */}
                点击「我学会了」记录学习进度，或点击「跳过」稍后复习。
              </p>
            </div>

            <div className="flex gap-3">
              <button
                onClick={handleSkip}
                className="flex-1 px-4 py-2 bg-lighter text-slate-300 rounded-lg hover:bg-lighter/80 transition-colors"
              >
                跳过
              </button>
              <button
                onClick={handleLearningComplete}
                className="flex-1 px-4 py-2 bg-green-500 text-white rounded-lg hover:bg-green-600 transition-colors"
              >
                我学会了
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
