export default function DataFeedback() {
  const overview = {
    articles: 50,
    views: 100000,
    likes: 5000,
    comments: 1000,
    shares: 500,
  }

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-white">数据反馈</h1>

      {/* Overview */}
      <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
        <div className="bg-background-light rounded-xl p-4 border border-lighter">
          <p className="text-slate-400 text-sm">文章数</p>
          <p className="text-2xl font-bold text-white">{overview.articles}</p>
        </div>
        <div className="bg-background-light rounded-xl p-4 border border-lighter">
          <p className="text-slate-400 text-sm">阅读量</p>
          <p className="text-2xl font-bold text-blue-400">{overview.views.toLocaleString()}</p>
        </div>
        <div className="bg-background-light rounded-xl p-4 border border-lighter">
          <p className="text-slate-400 text-sm">点赞数</p>
          <p className="text-2xl font-bold text-pink-400">{overview.likes.toLocaleString()}</p>
        </div>
        <div className="bg-background-light rounded-xl p-4 border border-lighter">
          <p className="text-slate-400 text-sm">评论数</p>
          <p className="text-2xl font-bold text-green-400">{overview.comments.toLocaleString()}</p>
        </div>
        <div className="bg-background-light rounded-xl p-4 border border-lighter">
          <p className="text-slate-400 text-sm">分享数</p>
          <p className="text-2xl font-bold text-orange-400">{overview.shares.toLocaleString()}</p>
        </div>
      </div>

      {/* Learning Stats */}
      <div className="bg-background-light rounded-xl border border-lighter p-6">
        <h2 className="text-lg font-semibold text-white mb-4">学习数据</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="p-4 bg-lighter rounded-lg">
            <p className="text-slate-400">书籍完成度</p>
            <div className="mt-2">
              <div className="flex justify-between text-sm mb-1">
                <span className="text-white">深度学习</span>
                <span className="text-green-400">68%</span>
              </div>
              <div className="h-2 bg-slate-700 rounded-full">
                <div className="h-2 bg-green-500 rounded-full" style={{ width: '68%' }}></div>
              </div>
            </div>
          </div>
          <div className="p-4 bg-lighter rounded-lg">
            <p className="text-slate-400">术语掌握</p>
            <div className="mt-2">
              <div className="flex justify-between text-sm mb-1">
                <span className="text-white">已掌握</span>
                <span className="text-blue-400">120/200</span>
              </div>
              <div className="h-2 bg-slate-700 rounded-full">
                <div className="h-2 bg-blue-500 rounded-full" style={{ width: '60%' }}></div>
              </div>
            </div>
          </div>
          <div className="p-4 bg-lighter rounded-lg">
            <p className="text-slate-400">学习效率</p>
            <p className="text-3xl font-bold text-purple-400 mt-2">85%</p>
            <p className="text-slate-400 text-sm">正确率</p>
          </div>
        </div>
      </div>
    </div>
  )
}
