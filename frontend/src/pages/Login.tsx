import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { authApi } from '../services/auth'
import { useAuthStore } from '../stores/authStore'

export default function Login() {
  const navigate = useNavigate()
  const setToken = useAuthStore((state) => state.setToken)
  const [isLogin, setIsLogin] = useState(true)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const [formData, setFormData] = useState({
    username: '',
    email: '',
    password: '',
  })

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError('')
    setLoading(true)

    try {
      if (isLogin) {
        // 登录
        const result = await authApi.login({
          username: formData.username,
          password: formData.password,
        })
        localStorage.setItem('access_token', result.access_token)
        setToken(result.access_token)
        navigate('/dashboard')
      } else {
        // 注册
        await authApi.register({
          username: formData.username,
          email: formData.email,
          password: formData.password,
        })
        // 注册成功后自动登录
        const result = await authApi.login({
          username: formData.username,
          password: formData.password,
        })
        localStorage.setItem('access_token', result.access_token)
        setToken(result.access_token)
        navigate('/dashboard')
      }
    } catch (err: any) {
      setError(err.response?.data?.detail || '操作失败，请重试')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-background flex items-center justify-center p-4">
      <div className="w-full max-w-md">
        {/* Logo */}
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-primary">MindForge</h1>
          <p className="text-slate-400 mt-2">AI 知识学习平台</p>
        </div>

        {/* Form */}
        <div className="bg-background-light rounded-xl border border-lighter p-6">
          <h2 className="text-2xl font-bold text-white mb-6">
            {isLogin ? '登录' : '注册'}
          </h2>

          {error && (
            <div className="mb-4 p-3 bg-red-500/10 border border-red-500 rounded-lg text-red-400 text-sm">
              {error}
            </div>
          )}

          <form onSubmit={handleSubmit} className="space-y-4">
            <div>
              <label className="block text-slate-400 text-sm mb-1">用户名</label>
              <input
                type="text"
                value={formData.username}
                onChange={(e) => setFormData({ ...formData, username: e.target.value })}
                className="w-full px-4 py-2 bg-lighter border border-lighter rounded-lg text-white focus:border-primary focus:outline-none"
                placeholder="请输入用户名"
                required
              />
            </div>

            {!isLogin && (
              <div>
                <label className="block text-slate-400 text-sm mb-1">邮箱</label>
                <input
                  type="email"
                  value={formData.email}
                  onChange={(e) => setFormData({ ...formData, email: e.target.value })}
                  className="w-full px-4 py-2 bg-lighter border border-lighter rounded-lg text-white focus:border-primary focus:outline-none"
                  placeholder="请输入邮箱"
                  required={!isLogin}
                />
              </div>
            )}

            <div>
              <label className="block text-slate-400 text-sm mb-1">密码</label>
              <input
                type="password"
                value={formData.password}
                onChange={(e) => setFormData({ ...formData, password: e.target.value })}
                className="w-full px-4 py-2 bg-lighter border border-lighter rounded-lg text-white focus:border-primary focus:outline-none"
                placeholder="请输入密码"
                required
              />
            </div>

            <button
              type="submit"
              disabled={loading}
              className="w-full py-3 bg-primary text-white rounded-lg hover:bg-primary-dark transition-colors disabled:opacity-50"
            >
              {loading ? '处理中...' : isLogin ? '登录' : '注册'}
            </button>
          </form>

          <div className="mt-6 text-center">
            <button
              onClick={() => setIsLogin(!isLogin)}
              className="text-slate-400 hover:text-primary transition-colors"
            >
              {isLogin ? '没有账号？点击注册' : '已有账号？点击登录'}
            </button>
          </div>
        </div>

        {/* Back */}
        <div className="text-center mt-6">
          <Link to="/dashboard" className="text-slate-400 hover:text-primary transition-colors">
            返回首页
          </Link>
        </div>
      </div>
    </div>
  )
}
