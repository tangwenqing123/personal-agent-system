# MindForge — 让项目真正跑起来

## 你是谁

你是 Claude Code，我是项目指挥者。你用 AI 生成了 MindForge 项目，骨架立好了但肉没长全。现在我告诉你真实数据在哪里，你按步骤修改代码，让项目能实际跑起来处理真实 EPUB 书籍。

## 项目现状

```
C:\Users\25714\Desktop\项目\个人项目练习\Agent\
├── backend/       # FastAPI 后端 (Python)
├── frontend/      # React 前端 (TypeScript + Vite)
├── .docs/         # 项目文档
└── docker-compose.yml
```

**核心问题**（你之前写的全是 mock/空壳）：
1. `backend/app/api/content.py` — 文章生成返回 `{"id":1,"title":"Generated..."}`，没调 Agent
2. `backend/app/workers/__init__.py` — 知识提取用硬编码 sample_text，不读真实文件
3. `backend/app/api/auth.py` 第53行 — JWT 过期时间 BUG，每次都多加8小时
4. 项目依赖 MySQL + Milvus + Redis + Celery，本地跑不起来
5. 前端 Dashboard 全是静态数据

## 真实数据

```
D:\dedaoshujiguanli\dedao-dl-windows-amd64\output\Ebook\
├── AI入门与通识/       17本 .epub
├── 深度学习/           17本 .epub
├── Python编程/          ...
├── 大模型与AIGC/        ...
│   ...共 42 个分类目录，449 本 EPUB
```

所有文件都是 ID_书名_作者.epub 格式。

## 你的任务（按顺序执行）

> ⚡ **测试策略**：先跑 3 本验证链路，通了再全量。脚本已加 `--limit 3` 参数。

### 第1步：后端改 SQLite，去掉 Docker 依赖

**修改 `backend/app/utils/config.py`**：
- 把 `DATABASE_URL` 默认值从 `mysql+pymysql://...` 改成 `sqlite:///./mindforge.db`
- 此刻其他配置先不动

**修改 `backend/app/models/database.py`**：
- 在 `create_engine` 上加 `connect_args={"check_same_thread": False}`
- 因为 SQLite 不支持跨线程共享连接

### 第2步：修复 JWT BUG

**修改 `backend/app/api/auth.py` 第48-54行**：

原代码：
```python
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    if expires_delta:
        expire = expires_delta
    to_encode.update({"exp": (timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES) + timedelta(hours=8))})
```

改成：
```python
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": datetime.utcnow() + expire})
```

记得加 `from datetime import datetime`。

### 第3步：创建数据摄取脚本 `backend/ingest_ebooks.py`

这个脚本是整个任务的核心。它是独立脚本（不依赖 FastAPI 启动），直接调用 ORM + Agent。

```python
"""
ingest_ebooks.py — 扫描 EPUB 目录，解析+提取知识元素，写入 SQLite
"""
import os
import sys
from pathlib import Path

# 添加项目根到 path
sys.path.insert(0, os.path.dirname(__file__))

from app.models.database import SessionLocal, init_db, engine, Base
from app.models.book import Book, BookStatus, VectorStatus
from app.models.knowledge import Terminology, Schema, MentalModel, InterpretationFramework
from app.services.file_parser import file_parser
from app.agents.knowledge_extractor import knowledge_extractor
from app.utils.logger import setup_logging

setup_logging()

EBOOK_ROOT = "D:\\dedaoshujiguanli\\dedao-dl-windows-amd64\\output\\Ebook"


def ingest_all(max_books: int = 0):
    """扫描 eBook 目录，提取知识元素
    Args:
        max_books: 最多处理几本书。0=不限制。
    """
    # 初始化数据库表
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    total_books = 0
    total_terms = 0
    total_schemas = 0
    total_models = 0
    total_frameworks = 0

    # 遍历所有分类目录
    categories = sorted(os.listdir(EBOOK_ROOT))
    for cat in categories:
        cat_path = os.path.join(EBOOK_ROOT, cat)
        if not os.path.isdir(cat_path) or cat == "images":
            continue

        epub_files = [f for f in os.listdir(cat_path) if f.endswith(".epub")]
        if not epub_files:
            continue

        print(f"\n📂 [{cat}] — {len(epub_files)} 本")

        for epub_name in sorted(epub_files):
            # 限制处理数量（测试用）
            if max_books > 0 and total_books >= max_books:
                print(f"\n⏹️ 已达上限 {max_books} 本，停止")
                db.close()
                _print_summary(total_books, total_terms, total_schemas, total_models, total_frameworks)
                return

            epub_path = os.path.join(cat_path, epub_name)

            # 解析书名和作者（从文件名提取 ID_书名_作者.epub）
            name_without_ext = epub_name[:-5]  # 去掉 .epub
            # 格式: ID_书名_作者.epub
            # 有些文件名可能没有作者
            parts = name_without_ext.split("_", 2)
            book_id_str = parts[0] if len(parts) >= 1 else ""
            title = parts[1] if len(parts) >= 2 else name_without_ext
            author = parts[2] if len(parts) >= 3 else ""

            # 检查是否已导入（用 book_id_str 作为 isbn 标记）
            existing = db.query(Book).filter(Book.isbn == book_id_str).first()
            if existing:
                print(f"  ⏭️ {title} — 已导入，跳过")
                continue

            print(f"  📖 {title} ({book_id_str})...", end=" ")

            try:
                # 1. 解析 EPUB
                parsed = file_parser.parse_epub(epub_path)

                if parsed.get("error"):
                    print(f"❌ 解析失败: {parsed['error']}")
                    continue

                # 2. 创建 Book 记录
                book = Book(
                    title=title,
                    author=author,
                    isbn=book_id_str,
                    summary=parsed.get("content", "")[:500],
                    file_url=epub_path,
                    total_chapters=len(parsed.get("chapters", [])),
                    status=BookStatus.PROCESSING,
                    vector_status=VectorStatus.PENDING,
                )
                db.add(book)
                db.commit()
                db.refresh(book)

                # 3. 知识提取
                content = parsed.get("content", "")
                # 截取前 10000 字作为样本（避免 token 太长）
                sample = content[:10000]
                if len(content) > 10000:
                    sample += content[-1000:]  # 加一点结尾内容

                result = knowledge_extractor.extract_all(sample)

                # 4. 保存提取结果
                # 术语
                for term in result.terminologies:
                    db.add(Terminology(
                        book_id=book.id,
                        term=term.term,
                        definition=term.definition,
                        first_defined_chapter=term.first_defined_chapter,
                        related_terms=term.related_terms,
                        occurrence_count=len(term.related_terms) + 1,
                    ))

                # 图式
                for schema in result.schemas:
                    db.add(Schema(
                        book_id=book.id,
                        name=schema.name,
                        description=schema.description,
                        code_pattern=schema.code_pattern,
                        occurrence_locations=[schema.location],
                        recurrence_count=1,
                    ))

                # 心智模型
                for model in result.mental_models:
                    db.add(MentalModel(
                        book_id=book.id,
                        name=model.name,
                        input_description=model.input_description,
                        processing_steps=model.processing_steps,
                        output_description=model.output_description,
                        side_effects=model.side_effects or "",
                        boundary_conditions=model.boundary_conditions,
                        chapter_reference=model.chapter_reference,
                    ))

                # 解释框架
                for fw in result.frameworks:
                    db.add(InterpretationFramework(
                        book_id=book.id,
                        name=fw.name,
                        scope=fw.scope,
                        content=fw.content,
                        location=fw.location,
                        chapter_reference=fw.chapter_reference,
                    ))

                book.status = BookStatus.COMPLETED
                db.commit()

                total_books += 1
                total_terms += len(result.terminologies)
                total_schemas += len(result.schemas)
                total_models += len(result.mental_models)
                total_frameworks += len(result.frameworks)

                print(f"✅ T={len(result.terminologies)} S={len(result.schemas)} M={len(result.mental_models)} F={len(result.frameworks)}")

            except Exception as e:
                db.rollback()
                print(f"❌ 错误: {e}")

    db.close()
    _print_summary(total_books, total_terms, total_schemas, total_models, total_frameworks)


def _print_summary(total_books, total_terms, total_schemas, total_models, total_frameworks):
    print(f"\n{'='*50}")
    print(f"📊 处理完成！")
    print(f"   书籍: {total_books} 本")
    print(f"   术语: {total_terms} 个")
    print(f"   图式: {total_schemas} 个")
    print(f"   心智模型: {total_models} 个")
    print(f"   解释框架: {total_frameworks} 个")
    print(f"{'='*50}")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="扫描并提取 EPUB 书籍知识元素")
    parser.add_argument("--limit", type=int, default=0,
                        help="限制处理数量（默认0=不限制）。测试时建议 --limit 3 先跑通")
    args = parser.parse_args()
    ingest_all(max_books=args.limit)
```

**写进去后手动安装依赖**：
```bash
cd /c/Users/25714/Desktop/项目/个人项目练习/Agent/backend
pip install -r requirements.txt
python ingest_ebooks.py
```

### 第4步：修复内容 API 对接真实 Agent

**修改 `backend/app/api/content.py`**：
- 把 `create_article` 中的 mock 返回改掉
- 从数据库读取 `TopicSelection` 记录
- 调用 `ContentGeneratorAgent.generate_article()` 生成真实内容
- 存入 `Article` 表并返回真实数据

### 第5步：验证

先测试 3 本，通了再全量：

```bash
cd /c/Users/25714/Desktop/项目/个人项目练习/Agent/backend
pip install -r requirements.txt

# 第1次：只跑 3 本验证链路
python ingest_ebooks.py --limit 3

# 如果 3 本 OK，全量跑
python ingest_ebooks.py
```

启动 API 验证：
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

然后验证：
```bash
curl http://localhost:8000/health
curl http://localhost:8000/api/books
```

---

## 关键约束

1. **不要改项目结构** — agents/models/services 的目录结构已合理，只改内容
2. **不要搞 Docker/Celery** — 用 SQLite 本地直跑，省掉所有基础设施
3. **SQLite 兼容** — 所有数据库操作必须支持 SQLite（别用 MySQL 特有的语法）
4. **每次修改前先读现有代码** — 不要覆盖已有的好代码
5. **不要改前端** — 这次只让后端能跑通数据处理就行
|6. **Windows 路径用 `\\\\` 或 `/` 都行** — Python 的 `Path` 能处理

---

## 你现在已经完成的部分 ✅

以上第1-4步已经做完。现在项目状态：

- ✅ **后端已全部改造完成**（SQLite / JWT修复 / ingest脚本 / content对接Agent）
- ✅ **ingest_ebooks.py** 已可以运行 `--limit 3` 测试
- ⛔ **等用户决定是否跑 ingest**
- ❌ **前端和后端没有联动**——下面是新任务

---

## 追加任务：前端对接后端 API

### 目标

前端当前所有数据全是硬编码静态数据。你要把每个 page 改成从后端 API 拉真实数据。

基本原则：
- **前端 service 层已写好**（`services/books.ts`, `services/content.ts` 等），直接调用
- **React Query hooks 已写好**（`hooks/useBooks.ts` 等），直接使用
- 你只需要改 `pages/*.tsx` 文件

### 需要改的文件

#### 1. `frontend/src/App.tsx` — 加登录路由

当前没有 `/login` 路由，但 `api.ts` 遇到 401 会跳转 `/login`。需要：

```tsx
import Login from './pages/Login'

// 在 Routes 里加
<Route path="/login" element={<Login />} />
```

创建 `frontend/src/pages/Login.tsx`，实现：
- 登录表单（用户名+密码）
- 调 `authApi.login()`（见 `services/auth.ts`）
- 成功后存 token 到 authStore，跳转到 `/dashboard`
- 注册链接

#### 2. `frontend/src/pages/Dashboard.tsx` — 从 API 拉数据

**改成从 API 获取真实数据**：
- 调用 `booksApi.list()` 获取书籍总数
- 调用 `useBooks()` hook 替代硬编码 stats
- 最近活动从后端获取（如果后端没有活动接口，显示最近导入的书籍）

> 注意：后端目前没有 `/api/feedback/stats` 之类的统计接口。Dashboard 的统计数据可以从 `books` API 获取：
> - 书籍总数 = books总条数
> - 其他统计暂时显示为 `-` 或 `0`，等后端有了再补

#### 3. `frontend/src/pages/BookDetail.tsx` — 从 API 拉真实数据

**当前问题**：用了 `useParams().id` 但所有数据是硬编码。

改成：
```tsx
import { useParams } from 'react-router-dom'
import { useBook } from '../hooks/useBooks'
import { useKnowledgeElements } from '../hooks/useKnowledge'

export default function BookDetail() {
  const { id } = useParams()
  const bookId = Number(id)
  const { data: book, isLoading } = useBook(bookId)
  // ...
}
```

- 从 API 拉 `GET /api/books/{id}` 获取书名、作者、简介
- 从 API 拉知识元素（术语/图式/心智模型/框架）
- 加载中显示 Loading 组件（`Loading.tsx` 已存在）
- 404 时显示提示

#### 4. `frontend/src/pages/ContentCreate.tsx` — 绑定 API

当前三个按钮点了没反应。改成：
- 点击"生成文章"→ 弹出选题选择框 → 调 `contentApi.createArticle()`
- 点击"生成图片"→ 弹 prompt 输入框 → 调 `contentApi.createImage()`
- **最近创作** → 从 API 拉最近的文章列表

> 后端 `/api/content/article` 已对接 ContentGeneratorAgent，调用会真实触发生成

#### 5. 其他页面（`HotTopics.tsx`, `TopicSelection.tsx`, `Distribution.tsx`, `DataFeedback.tsx`）

这些页面后端 API 里很多还是 mock（`selection.py`、`topics.py`、`feedback.py` 等还没改造）。

**策略**：只改 UI 不绑定数据，或者加 loading 状态提示"功能开发中"——优先保证已存在的 API 能跑通。

### 需要新增的 hook

可能缺少一些 hooks，如果 `hooks/` 下有缺失的（如 `useKnowledge.ts`），按 `useBooks.ts` 的模式创建：

```tsx
// hooks/useKnowledge.ts
import { useQuery } from '@tanstack/react-query';
import { get } from '../services/api';

export function useTerminologies(bookId: number) {
  return useQuery({
    queryKey: ['terminologies', bookId],
    queryFn: () => get(`/books/${bookId}/terminologies`),
    enabled: !!bookId,
  });
}
// ... 类似的 schema, mental_models, frameworks
```

### 验证

改完后：
```bash
cd /c/Users/25714/Desktop/项目/个人项目练习/Agent/frontend
npm install   # 如果没装过依赖
npm run dev   # 启动前端开发服务器
```

前端跑到 `http://localhost:5173`，后端 `http://localhost:8000`。

打开浏览器验证：
1. 书籍列表页能显示真实书籍
2. 点击书籍进入详情，能看到真实数据
3. 内容创作页按钮有反应
