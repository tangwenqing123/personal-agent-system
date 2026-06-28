# MindForge - 开发规范

## 一、技术栈规范

### 1.1 前端技术栈

| 技术 | 版本 | 用途 |
|------|------|------|
| React | 18.x | UI框架 |
| TypeScript | 5.x | 类型系统 |
| Vite | 5.x | 构建工具 |
| Tailwind CSS | 3.x | 样式方案 |
| Zustand | 4.x | 状态管理 |
| React Router | 6.x | 路由方案 |
| Axios | 1.x | HTTP请求 |
| ECharts | 5.x | 数据可视化 |
| React Query | 5.x | 服务端状态管理 |

#### 1.1.1 组件开发规范

- 使用函数式组件，不使用class组件
- 所有组件必须有TypeScript类型定义
- Props类型命名规则：`组件名Props`（如`BookCardProps`）
- 组件文件使用PascalCase（如`BookCard.tsx`）
- 一个组件一个文件，文件名与组件名一致

#### 1.1.2 样式规范

- 只使用Tailwind CSS，不写自定义CSS
- 主色调：`#3B82F6`（蓝色）
- 圆角：`rounded-lg`（8px）
- 按钮：`px-4 py-2`，hover时变深色
- 输入框：`border-gray-300`，focus时`border-blue-500`
- 背景：深色主题，使用`bg-slate-900`为主

#### 1.1.3 状态管理规范

- 全局状态使用Zustand
- 服务端数据使用React Query
- 组件局部状态使用useState/useReducer

### 1.2 后端技术栈

| 技术 | 版本 | 用途 |
|------|------|------|
| Python | 3.11 | 运行环境 |
| FastAPI | 0.109.x | Web框架 |
| SQLAlchemy | 2.0.x | ORM框架 |
| LangChain | 0.1.x | Agent框架 |
| LangGraph | 0.0.x | 工作流编排 |
| Pydantic | 2.x | 数据验证 |
| Alembic | 1.13.x | 数据库迁移 |
| Celery | 5.x | 任务队列 |
| Uvicorn | 0.27.x | ASGI服务器 |

#### 1.2.1 代码规范

- 使用Python 3.11+类型注解
- 所有函数必须有返回类型注解
- 类继承必须指定泛型类型
- 使用 datacaclass 或 Pydantic BaseModel

#### 1.2.2 API设计规范

- RESTful风格URL
- 使用HTTP方法语义（GET/POST/PUT/DELETE）
- 统一响应格式
- 错误处理使用HTTP状态码

#### 1.2.3 Agent开发规范

- 使用LangGraph编排工作流
- 提示词模板独立文件存放
- Agent输出必须结构化
- 关键步骤添加日志

---

## 二、命名规范

### 2.1 文件命名

| 类型 | 规则 | 示例 |
|------|------|------|
| 组件文件 | PascalCase | `BookCard.tsx` |
| 工具函数 | camelCase | `formatDate.ts` |
| 常量 | UPPER_SNAKE_CASE | `API_URL.ts` |
| 类型定义 | PascalCase | `BookType.ts` |
| 配置文件 | camelCase | `config.ts` |
| 测试文件 | PascalCase.test.ts | `BookCard.test.ts` |

### 2.2 代码命名

| 类型 | 规则 | 示例 |
|------|------|------|
| 变量 | camelCase | `bookList` |
| 函数 | camelCase | `getBooks()` |
| 类 | PascalCase | `BookService` |
| 接口/类型 | PascalCase | `BookItem` |
| 常量 | UPPER_SNAKE_CASE | `MAX_RETRY` |
| 枚举 | PascalCase | `BookStatus` |
| 枚举值 | UPPER_SNAKE_CASE | `BookStatus.PENDING` |

### 2.3 API路由命名

| 方法 | 用途 | 示例 |
|------|------|------|
| GET | 获取资源 | GET /api/books |
| GET | 获取单个 | GET /api/books/{id} |
| POST | 创建资源 | POST /api/books |
| PUT | 完整更新 | PUT /api/books/{id} |
| PATCH | 部分更新 | PATCH /api/books/{id} |
| DELETE | 删除资源 | DELETE /api/books/{id} |

---

## 三、目录结构规范

### 3.1 后端目录结构

```
backend/
├── app/
│   ├── api/              # API路由
│   │   └── v1/
│   │       ├── endpoints/ # 路由处理函数
│   │       └── router.py  # 路由组装
│   │
│   ├── agents/           # Agent智能体
│   │   ├── prompts/      # 提示词模板
│   │   └── workflows/   # 工作流定义
│   │
│   ├── models/           # 数据模型（SQLAlchemy）
│   │   ├── db.py        # 数据库配置
│   │   └── entities/    # 实体类
│   │
│   ├── schemas/          # Pydantic模型
│   │   └── requests/   # 请求模型
│   │   └── responses/   # 响应模型
│   │
│   ├── services/         # 业务逻辑
│   │   └── impl/       # 业务实现
│   │
│   ├── utils/           # 工具函数
│   │   ├── config.py   # 配置管理
│   │   ├── logger.py  # 日志工具
│   │   └── security.py # 安全工具
│   │
│   ├── workers/         # Celery任务
│   │   └── tasks/     # 任务定义
│   │
│   ├── main.py         # 应用入口
│   └── deps.py         # FastAPI依赖
│
├── tests/              # 测试
│   ├── api/           # API测试
│   ├── agents/        # Agent测试
│   └── utils/         # 工具测试
│
├── alembic/           # 数据库迁移
│   └── versions/     # 迁移脚本
│
├── scripts/           # 脚本
│   └── init_db.py   # 初始化脚本
│
├── requirements.txt   # 依赖
├── .env.example      # 环境变量示例
└── pytest.ini         # 测试配置
```

### 3.2 前端目录结构

```
frontend/
├── public/
│   ├── index.html
│   └── favicon.ico
│
├── src/
│   ├── assets/          # 静态资源
│   │   ├── images/
│   │   └── fonts/
│   │
│   ├── components/     # 组件
│   │   ├── common/     # 通用组件
│   │   │   ├── Button/
│   │   │   ├── Input/
│   │   │   ├── Modal/
│   │   │   └── Loader/
│   │   │
│   │   ├── layout/     # 布局组件
│   │   │   ├── Header/
│   │   │   ├── Sidebar/
│   │   │   └── Footer/
│   │   │
│   │   └── features/   # 功能组件
│   │       ├── books/
│   │       ├── learning/
│   │       └── content/
│   │
│   ├── pages/          # 页面
│   │   ├── BookList/
│   │   ├── BookDetail/
│   │   ├── Learning/
│   │   └── ...
│   │
│   ├── hooks/          # 自定义Hooks
│   │   ├── useBooks.ts
│   │   ├── useAuth.ts
│   │   └── ...
│   │
│   ├── services/       # API服务
│   │   ├── api.ts     # Axios实例
│   │   ├── books.ts
│   │   └── ...
│   │
│   ├── stores/         # 状态管理
│   │   ├── authStore.ts
│   │   └── ...
│   │
│   ├── types/          # 类型定义
│   │   ├── api.ts     # API类型
│   │   ├── book.ts
│   │   └── ...
│   │
│   ├── utils/         # 工具函数
│   │   ├── format.ts
│   │   └── validate.ts
│   │
│   ├── App.tsx        # 根组件
│   ├── main.tsx       # 入口文件
│   └── index.css      # 全局样式
│
├── package.json
├── tsconfig.json
├── vite.config.ts
├── tailwind.config.js
└── .env.example
```

---

## 四、代码规范

### 4.1 注释规范

#### 4.1.1 文件注释

每个文件开头必须有注释，说明文件用途：

```typescript
/**
 * 书籍相关API服务
 * 提供书籍的CRUD操作接口
 */
```

#### 4.1.2 函数注释

复杂逻辑必须添加JSDoc注释：

```typescript
/**
 * 获取书籍列表
 * @param page - 页码，从1开始
 * @param pageSize - 每页数量
 * @returns 书籍列表和总数
 */
async function getBooks(page: number, pageSize: number): Promise<BookListResponse>
```

#### 4.1.3 注释原则

- 注释要说明"为什么"而不只是"是什么"
- 复杂业务逻辑必须加注释
- 注释保持与代码同步更新

### 4.2 导入顺序

导入顺序必须严格遵守：

```typescript
// 1. React相关
import React, { useState, useEffect } from 'react';

// 2. 第三方库
import { useQuery } from '@tanstack/react-query';
import { useNavigate } from 'react-router-dom';
import { Button, Modal } from 'antd';

// 3. 项目内部模块
import { useAuthStore } from '@/stores/authStore';
import { BookCard } from '@/components/books/BookCard';
import { getBooks } from '@/services/books';

// 4. 类型定义
import type { Book } from '@/types';

// 5. 工具函数
import { formatDate } from '@/utils/format';
```

### 4.3 错误处理

#### 4.3.1 API错误处理

所有API调用必须处理错误：

```typescript
async function getBooks() {
  try {
    const response = await api.get('/books');
    return response.data;
  } catch (error) {
    if (axios.isAxiosError(error)) {
      if (error.response?.status === 401) {
        // 处理未授权
      } else if (error.response?.status === 404) {
        // 处理资源不存在
      } else {
        // 处理其他错误
      }
    }
    throw error;
  }
}
```

#### 4.3.2 前端错误边界

组件需要有错误处理：

```typescript
function BookList() {
  const { data, isLoading, error } = useQuery({
    queryKey: ['books'],
    queryFn: getBooks,
  });

  if (isLoading) return <Loader />;
  if (error) return <ErrorMessage error={error} />;

  return <BookGrid books={data} />;
}
```

---

## 五、安全规范

### 5.1 敏感信息

- 所有API Key使用环境变量
- `.env`文件必须加入`.gitignore`
- 创建`.env.example`作为模板
- 敏感API调用必须在后端进行

### 5.2 用户输入

- 所有用户输入必须验证
- 前端和后端都要验证
- 使用参数化查询防止SQL注入
- 避免使用`dangerouslySetInnerHTML`

### 5.3 认证授权

- 使用JWT进行身份验证
- 密码必须加密存储（bcrypt）
- 敏感操作需要重新验证
- 实现基于角色的权限控制

### 5.4 传输安全

- 生产环境使用HTTPS
- Cookie设置Secure和HttpOnly
- 使用SameSite防止CSRF
- 敏感数据传输加密

---

## 六、样式规范

### 6.1 色彩规范

```javascript
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: '#3B82F6', // 主色调
          light: '#60A5FA',
          dark: '#2563EB',
        },
        background: {
          DEFAULT: '#0F172A', // 深色背景
          light: '#1E293B',
          lighter: '#334155',
        },
      },
    },
  },
}
```

### 6.2 间距规范

使用Tailwind标准间距：

```html
<!-- 组件间距 -->
<div class="space-y-4">...</div>

<!-- 卡片内边距 -->
<div class="p-4">...</div>

<!-- 按钮内边距 -->
<button class="px-4 py-2">...</button>
```

### 6.3 响应式规范

```html
<!-- 移动端优先 -->
<div class="w-full md:w-1/2 lg:w-1/3">...</div>
```

---

## 七、Git规范

### 7.1 分支命名

| 分支类型 | 命名规则 | 示例 |
|----------|----------|------|
| 主分支 | main | main |
| 开发分支 | develop | develop |
| 功能分支 | feature/功能名 | feature/book-management |
| 修复分支 | fix/问题描述 | fix/login-error |
| 发布分支 | release/v版本 | release/v1.0.0 |

### 7.2 提交信息

```
<type>(<scope>): <subject>

<body>

<footer>
```

类型：
- feat: 新功能
- fix: 修复
- docs: 文档
- style: 样式
- refactor: 重构
- test: 测试
- chore: 构建

---

## 八、测试规范

### 8.1 单元测试

- 核心业务逻辑必须有测试
- 测试覆盖关键路径
- 使用describe-it模式

### 8.2 集成测试

- API端到端测试
- 数据库操作测试

---

## 九、文档规范

### 9.1 代码文档

- 公共API必须有注释
- 复杂逻辑必须添加说明
- 保持文档与代码同步

### 9.2 项目文档

- README.md保持最新
- 重要配置有说明
- 环境变量有注释

---

## 十、违规处理

### 10.1 代码审查

- 所有代码必须经过审查
- 审查要点：规范遵守、错误处理、安全性

### 10.2 自动检查

- 使用ESLint检查前端代码
- 使用Flake8/Pylint检查后端代码
- 使用Prettier统一代码格式

---

## 十一、规范更新

| 日期 | 版本 | 更新内容 |
|------|------|----------|
| 2026-06-12 | v1.0 | 初始规范 |
