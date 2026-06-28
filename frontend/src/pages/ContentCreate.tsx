import { useState } from 'react'
import { contentApi } from '@/services/content'
import { topicsApi } from '@/services/topics'

interface Topic {
  id: number
  title: string
  status: string
}

export default function ContentCreate() {
  const [loading, setLoading] = useState<string | null>(null)
  const [showArticleModal, setShowArticleModal] = useState(false)
  const [showImageModal, setShowImageModal] = useState(false)
  const [showTopicSelect, setShowTopicSelect] = useState(false)
  const [topics, setTopics] = useState<Topic[]>([])
  const [selectedTopicId, setSelectedTopicId] = useState<number | null>(null)
  const [imagePrompt, setImagePrompt] = useState('')
  const [result, setResult] = useState<any>(null)

  // 加载选题列表
  const loadTopics = async () => {
    try {
      const response = await topicsApi.getHot({ page_size: 10 })
      // 转换格式
      const formattedTopics: Topic[] = response.items.map((t: any) => ({
        id: t.id,
        title: t.topic,
        status: 'active',
      }))
      setTopics(formattedTopics)
      setShowTopicSelect(true)
    } catch (error) {
      console.error('加载选题失败:', error)
      alert('加载选题失败，请重试')
    }
  }

  // 生成文章
  const handleGenerateArticle = async () => {
    if (!selectedTopicId) {
      alert('请选择一个选题')
      return
    }

    setLoading('article')
    setShowTopicSelect(false)
    setShowArticleModal(false)
    setResult(null)

    try {
      const response = await contentApi.createArticle({
        topic_id: selectedTopicId,
        outline: [],
        style: 'technical',
      })
      setResult(response)
      alert('文章生成成功！')
    } catch (error: any) {
      console.error('生成文章失败:', error)
      alert(error.response?.data?.detail || '生成文章失败，请重试')
    } finally {
      setLoading(null)
      setSelectedTopicId(null)
    }
  }

  // 生成图片
  const handleGenerateImage = async () => {
    if (!imagePrompt.trim()) {
      alert('请输入图片描述')
      return
    }

    setLoading('image')
    setShowImageModal(false)
    setResult(null)

    try {
      const response = await contentApi.createImage({
        prompt: imagePrompt,
        style: 'technical_diagram',
        size: '1024x1024',
      })
      setResult(response)
      if (response.success) {
        alert('图片生成请求已提交！')
      }
    } catch (error: any) {
      console.error('生成图片失败:', error)
      alert(error.response?.data?.detail || '生成图片失败，请重试')
    } finally {
      setLoading(null)
      setImagePrompt('')
    }
  }

  // 生成视频
  const handleGenerateVideo = async () => {
    if (!selectedTopicId) {
      // 提示需要先选择选题
      alert('请先生成文章（选择选题）')
      return
    }

    setLoading('video')
    setResult(null)

    try {
      const response = await contentApi.createVideo({
        topic_id: selectedTopicId,
        duration: 300,
      })
      setResult(response)
      if (response.success) {
        alert('视频脚本生成请求已提交！')
      }
    } catch (error: any) {
      console.error('生成视频失败:', error)
      alert(error.response?.data?.detail || '生成视频失败，请重试')
    } finally {
      setLoading(null)
    }
  }

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-white">内容创作</h1>

      {/* 生成按钮 */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <button
          onClick={() => loadTopics()}
          disabled={loading === 'article'}
          className="p-8 bg-background-light rounded-xl border border-lighter hover:border-primary transition-colors group disabled:opacity-50"
        >
          <span className="text-5xl">📝</span>
          <h3 className="text-lg font-semibold text-white mt-4 group-hover:text-primary">
            {loading === 'article' ? '生成中...' : '生成文章'}
          </h3>
          <p className="text-slate-400 text-sm mt-2">基于选题生成技术文章</p>
        </button>

        <button
          onClick={() => setShowImageModal(true)}
          disabled={loading === 'image'}
          className="p-8 bg-background-light rounded-xl border border-lighter hover:border-primary transition-colors group disabled:opacity-50"
        >
          <span className="text-5xl">🖼️</span>
          <h3 className="text-lg font-semibold text-white mt-4 group-hover:text-primary">
            {loading === 'image' ? '生成中...' : '生成图片'}
          </h3>
          <p className="text-slate-400 text-sm mt-2">AI生成配图和示意图</p>
        </button>

        <button
          onClick={handleGenerateVideo}
          disabled={loading === 'video'}
          className="p-8 bg-background-light rounded-xl border border-lighter hover:border-primary transition-colors group disabled:opacity-50"
        >
          <span className="text-5xl">🎬</span>
          <h3 className="text-lg font-semibold text-white mt-4 group-hover:text-primary">
            {loading === 'video' ? '生成中...' : '生成视频'}
          </h3>
          <p className="text-slate-400 text-sm mt-2">生成视频脚本和分镜</p>
        </button>
      </div>

      {/* 结果展示 */}
      {result && (
        <div className="bg-background-light rounded-xl border border-lighter p-6">
          <h2 className="text-lg font-semibold text-white mb-4">生成结果</h2>
          <pre className="text-slate-300 text-sm whitespace-pre-wrap bg-lighter p-4 rounded-lg overflow-auto max-h-96">
            {JSON.stringify(result, null, 2)}
          </pre>
        </div>
      )}

      {/* 最近创作 - 占位符 */}
      <div className="bg-background-light rounded-xl border border-lighter p-6">
        <h2 className="text-lg font-semibold text-white mb-4">最近创作</h2>
        <div className="text-center py-8">
          <p className="text-slate-400">暂无创作记录</p>
          <p className="text-slate-500 text-sm mt-1">点击上方按钮开始创作</p>
        </div>
      </div>

      {/* 选题选择弹窗 */}
      {showTopicSelect && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
          <div className="bg-background-light rounded-xl p-6 w-full max-w-md border border-lighter">
            <h2 className="text-xl font-bold text-white mb-4">选择选题</h2>
            <div className="space-y-2 max-h-64 overflow-auto">
              {topics.map((topic) => (
                <button
                  key={topic.id}
                  onClick={() => setSelectedTopicId(topic.id)}
                  className={`w-full text-left p-3 rounded-lg transition-colors ${
                    selectedTopicId === topic.id
                      ? 'bg-primary text-white'
                      : 'bg-lighter text-slate-300 hover:bg-lighter/80'
                  }`}
                >
                  {topic.title}
                </button>
              ))}
            </div>
            <div className="flex gap-3 mt-4">
              <button
                onClick={() => {
                  setShowTopicSelect(false)
                  setSelectedTopicId(null)
                }}
                className="flex-1 py-2 bg-lighter text-slate-300 rounded-lg hover:bg-lighter/80"
              >
                取消
              </button>
              <button
                onClick={handleGenerateArticle}
                className="flex-1 py-2 bg-primary text-white rounded-lg hover:bg-primary-dark"
              >
                生成文章
              </button>
            </div>
          </div>
        </div>
      )}

      {/* 图片生成弹窗 */}
      {showImageModal && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
          <div className="bg-background-light rounded-xl p-6 w-full max-w-md border border-lighter">
            <h2 className="text-xl font-bold text-white mb-4">生成图片</h2>
            <div>
              <label className="block text-slate-400 text-sm mb-1">图片描述</label>
              <textarea
                value={imagePrompt}
                onChange={(e) => setImagePrompt(e.target.value)}
                className="w-full px-4 py-2 bg-lighter border border-lighter rounded-lg text-white focus:border-primary focus:outline-none resize-none"
                rows={4}
                placeholder="请描述你想要生成的图片，例如：神经网络结构示意图，显示输入层、隐藏层和输出层"
              />
            </div>
            <div className="flex gap-3 mt-4">
              <button
                onClick={() => {
                  setShowImageModal(false)
                  setImagePrompt('')
                }}
                className="flex-1 py-2 bg-lighter text-slate-300 rounded-lg hover:bg-lighter/80"
              >
                取消
              </button>
              <button
                onClick={handleGenerateImage}
                className="flex-1 py-2 bg-primary text-white rounded-lg hover:bg-primary-dark"
              >
                生成
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
