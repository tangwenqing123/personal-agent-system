export default function Header() {
  return (
    <header className="h-14 bg-background-light border-b border-lighter flex items-center justify-between px-6">
      <h1 className="text-lg font-semibold text-white">MindForge</h1>
      <div className="flex items-center gap-4">
        <button className="px-3 py-1.5 text-sm text-slate-300 hover:text-white transition-colors">
          通知
        </button>
        <div className="w-8 h-8 rounded-full bg-primary flex items-center justify-center text-white text-sm font-medium">
          U
        </div>
      </div>
    </header>
  )
}
