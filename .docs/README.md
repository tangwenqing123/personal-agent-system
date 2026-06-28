# MindForge - AI知识学习平台

## 一、项目概述

### 1.1 项目背景

在AI技术快速发展的今天，如何高效地输入、学习和输出AI知识成为了一个重要课题。本项目MindForge旨在构建一个基于智能体架构的AI知识学习平台，通过从书籍中抽取结构化的知识元素，建立知识库，并支持学习追踪、热点追踪、选题策划、内容创作与分发的完整链路。

### 1.2 项目目标

- 构建一个可以系统化学习AI知识的平台
- 从书籍中自动提取4个核心知识元素：术语表、图式、心智模型、解释框架
- 建立向量知识库，支持语义检索
- 提供学习路径规划和记忆追踪功能
- 跟踪AI领域热点，智能生成选题
- 支持文章、图片、视频内容的创作
- 实现多平台内容分发和数据反馈

### 1.3 核心功能模块

#### 1.3.1 知识库模块

知识库是平台的核心，负责书籍的管理和知识元素的提取。平台从输入的书籍中提取四个核心元素：

- **术语表（Terminology）**：首次定义的名词、反复出现且用于解释其他概念的名词
- **图式（Schema）**：至少出现2次且结构可复现的代码、逻辑模式
- **心智模型（Mental Model）**：能回答输入、处理步骤、输出、副作用、边界条件这四个问题的知识结构
- **解释框架（Interpretation Framework）**：作者对整个领域或子领域的系统性看法

#### 1.3.2 向量库模块

使用Milvus向量数据库存储书籍全文的向量表示，支持语义相似度检索。用户可以通过自然语言查询，快速找到相关内容。

#### 1.3.3 学习模块

基于提取的知识元素，为用户生成个性化的学习路径。支持记忆追踪算法，根据艾宾浩斯遗忘曲线安排复习计划。

#### 1.3.4 热点追踪模块

实时跟踪AI领域的热点话题，从多个数据源获取热门内容，分析趋势和关联知识。

#### 1.3.5 选题策划模块

基于知识库和热点追踪的结果，智能生成内容选题。支持自动选题和人工选题两种模式。

#### 1.3.6 内容创作模块

支持文章、图片、视频三种内容形式的生成。采用多Agent协作，生成高质量内容。

#### 1.3.7 分发模块

支持多平台内容分发，包括微信公众号、知乎、微博、B站等主流平台。

#### 1.3.8 数据反馈模块

收集和展示学习数据和内容效果数据，包括阅读量、点赞、评论、分享等指标。

---

## 二、技术栈

### 2.1 前端技术

| 技术 | 版本 | 说明 |
|------|------|------|
| React | 18.x | UI框架 |
| TypeScript | 5.x | 类型安全 |
| Vite | 5.x | 构建工具 |
| Tailwind CSS | 3.x | 样式方案 |
| Zustand | 4.x | 状态管理 |
| React Router | 6.x | 路由方案 |
| ECharts | 5.x | 数据可视化 |
| React Query | 5.x | 数据请求管理 |

### 2.2 后端技术

| 技术 | 版本 | 说明 |
|------|------|------|
| Python | 3.11 | 运行环境 |
| FastAPI | 0.109.x | Web框架 |
| SQLAlchemy | 2.0.x | ORM框架 |
| LangChain | 0.1.x | Agent框架 |
| LangGraph | 0.0.x | 工作流编排 |
| Pydantic | 2.x | 数据验证 |
| Celery | 5.x | 任务队列 |
| Redis | 7.x | 缓存和消息队列 |

### 2.3 数据存储

| 技术 | 版本 | 说明 |
|------|------|------|
| MySQL | 8.0.x | 关系型数据库 |
| Milvus | 2.3.x | 向量数据库 |
| Redis | 7.x | 缓存层 |

### 2.4 外部服务

| 服务 | 用途 |
|------|------|
| OpenAI API | 大语言模型 |
| DALL-E / Midjourney | 图片生成 |
| 微信公众号API | 内容分发 |
| 知乎API | 内容分发 |

---

## 三、目录结构

```
mindforge/
├── .docs/                      # 项目文档
│   ├── README.md              # 项目概述
│   ├── TODO.md                # 开发进度
│   ├── RULES.md               # 开发规范
│   ├── API.md                 # API接口文档
│   └── QUALITY.md             # 质量与安全检查
│
├── backend/                    # 后端项目
│   ├── app/
│   │   ├── api/              # API路由
│   │   │   ├── __init__.py
│   │   │   ├── books.py      # 书籍相关接口
│   │   │   ├── learning.py   # 学习相关接口
│   │   │   ├── topics.py     # 热点相关接口
│   │   │   ├── selection.py  # 选题相关接口
│   │   │   ├── content.py    # 内容相关接口
│   │   │   ├── distribute.py # 分发相关接口
│   │   │   └── feedback.py   # 反馈相关接口
│   │   │
│   │   ├── agents/           # Agent智能体
│   │   │   ├── __init__.py
│   │   │   ├── knowledge_extractor.py    # 知识提取Agent
│   │   │   ├── learning_agent.py        # 学习Agent
│   │   │   ├── content_generator.py     # 内容生成Agent
│   │   │   └── workflow.py               # 工作流编排
│   │   │
│   │   ├── models/           # 数据模型
│   │   │   ├── __init__.py
│   │   │   ├── database.py   # 数据库配置
│   │   │   ├── book.py       # 书籍模型
│   │   │   ├── knowledge.py  # 知识元素模型
│   │   │   ├── learning.py   # 学习记录模型
│   │   │   ├── topic.py       # 热点话题模型
│   │   │   ├── selection.py  # 选题模型
│   │   │   ├── content.py     # 内容模型
│   │   │   └── user.py        # 用户模型
│   │   │
│   │   ├── services/         # 业务逻辑
│   │   │   ├── __init__.py
│   │   │   ├── book_service.py       # 书籍服务
│   │   │   ├── knowledge_service.py  # 知识服务
│   │   │   ├── vector_service.py     # 向量服务
│   │   │   ├── learning_service.py   # 学习服务
│   │   │   ├── topic_service.py      # 热点服务
│   │   │   ├── selection_service.py  # 选题服务
│   │   │   ├── content_service.py    # 内容服务
│   │   │   ├── distribute_service.py # 分发服务
│   │   │   └── feedback_service.py   # 反馈服务
│   │   │
│   │   ├── utils/            # 工具函数
│   │   │   ├── __init__.py
│   │   │   ├── config.py      # 配置管理
│   │   │   ├── security.py    # 安全工具
│   │   │   ├── logger.py      # 日志工具
│   │   │   └── helpers.py     # 辅助函数
│   │   │
│   │   ├── schemas/           # Pydantic模型
│   │   │   ├── __init__.py
│   │   │   ├── book.py
│   │   │   ├── knowledge.py
│   │   │   ├── learning.py
│   │   │   └── ...
│   │   │
│   │   ├── dependencies.py    # FastAPI依赖
│   │   ├── main.py            # 应用入口
│   │   └── __init__.py
│   │
│   ├── alembic/              # 数据库迁移
│   │   └── versions/
│   │
│   ├── tests/                # 测试目录
│   │
│   ├── requirements.txt      # Python依赖
│   ├── .env.example          # 环境变量示例
│   └── pytest.ini            # 测试配置
│
├── frontend/                  # 前端项目
│   ├── public/
│   │   └── index.html
│   │
│   ├── src/
│   │   ├── components/       # 组件
│   │   │   ├── common/        # 通用组件
│   │   │   │   ├── Button.tsx
│   │   │   │   ├── Input.tsx
│   │   │   │   ├── Modal.tsx
│   │   │   │   └── ...
│   │   │   │
│   │   │   ├── layout/        # 布局组件
│   │   │   │   ├── Header.tsx
│   │   │   │   ├── Sidebar.tsx
│   │   │   │   └── ...
│   │   │   │
│   │   │   ├── knowledge/     # 知识库组件
│   │   │   │   ├── BookCard.tsx
│   │   │   │   ├── TerminologyCard.tsx
│   │   │   │   ├── SchemaCard.tsx
│   │   │   │   ├── MentalModelCard.tsx
│   │   │   │   └── FrameworkCard.tsx
│   │   │   │
│   │   │   ├── learning/      # 学习组件
│   │   │   │   ├── LearningPath.tsx
│   │   │   │   ├── ReviewCard.tsx
│   │   │   │   └── ...
│   │   │   │
│   │   │   ├── content/       # 内容组件
│   │   │   │   ├── ArticleEditor.tsx
│   │   │   │   └── ...
│   │   │   │
│   │   │   └── charts/        # 图表组件
│   │   │       ├── HotTopicChart.tsx
│   │   │       └── ...
│   │   │
│   │   ├── pages/             # 页面
│   │   │   ├── BookList.tsx
│   │   │   ├── BookDetail.tsx
│   │   │   ├── Learning.tsx
│   │   │   ├── HotTopics.tsx
│   │   │   ├── TopicSelection.tsx
│   │   │   ├── ContentCreate.tsx
│   │   │   ├── Distribution.tsx
│   │   │   ├── DataFeedback.tsx
│   │   │   └── Settings.tsx
│   │   │
│   │   ├── hooks/             # 自定义Hooks
│   │   │   ├── useBooks.ts
│   │   │   ├── useLearning.ts
│   │   │   └── ...
│   │   │
│   │   ├── services/          # API服务
│   │   │   ├── api.ts          # Axios实例
│   │   │   ├── books.ts
│   │   │   ├── learning.ts
│   │   │   └── ...
│   │   │
│   │   ├── stores/            # 状态管理
│   │   │   ├── useAuthStore.ts
│   │   │   ├── useBookStore.ts
│   │   │   └── ...
│   │   │
│   │   ├── types/             # TypeScript类型
│   │   │   ├── book.ts
│   │   │   ├── knowledge.ts
│   │   │   └── ...
│   │   │
│   │   ├── utils/             # 工具函数
│   │   │   ├── format.ts
│   │   │   └── ...
│   │   │
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   └── index.css
│   │
│   ├── package.json
│   ├── tsconfig.json
│   ├── vite.config.ts
│   ├── tailwind.config.js
│   └── .env.example
│
├── docker-compose.yml          # Docker编排
├── README.md                   # 项目根README
└── .gitignore
```

---

## 四、系统架构

### 4.1 整体架构图

MindForge采用前后端分离的架构，后端使用Python FastAPI构建RESTful API，前端使用React构建单页应用。

```mermaid
graph TB
    subgraph Frontend["前端 (React + TypeScript)"]
        F1[知识库]
        F2[学习中心]
        F3[热点追踪]
        F4[选题策划]
        F5[内容创作]
        F6[分发管理]
        F7[数据反馈]
    end

    subgraph API["API Gateway (FastAPI)"]
        API1[认证]
        API2[限流]
        API3[路由]
    end

    subgraph Agents["Agent 智能体"]
        A1[知识提取Agent]
        A2[学习Agent]
        A3[内容生成Agent]
        A4[热点分析Agent]
    end

    subgraph Data["数据访问层"]
        DB[(MySQL)]
        MV[(Milvus)]
        RC[(Redis)]
    end

    F1 & F2 & F3 & F4 & F5 & F6 & F7 --> API
    API --> Agents
    Agents --> Data

    DB --- MV --- RC
```

### 4.2 Agent工作流

知识提取采用LangGraph进行工作流编排：

```mermaid
flowchart TD
    A[输入书籍文本] --> B[文本分块]
    B --> C{并行提取4元素}
    
    C --> D1[术语表提取]
    C --> D2[图式识别]
    C --> D3[心智模型提取]
    C --> D4[解释框架提取]
    
    D1 --> E[向量化存储]
    D2 --> E
    D3 --> E
    D4 --> E
    
    E --> F[(Milvus向量库)]
    E --> G[返回提取结果]

    subgraph 术语表提取
        D1 --> D11[识别首次定义名词]
        D11 --> D12[识别反复出现术语]
        D12 --> D13[排除人名地名]
    end

    subgraph 图式识别
        D2 --> D21[代码模式识别]
        D21 --> D22[逻辑模式识别]
        D22 --> D23[重复检测]
    end

    subgraph 心智模型提取
        D3 --> D31[提取输入描述]
        D31 --> D32[提取处理步骤]
        D32 --> D33[提取输出/副作用]
        D33 --> D34[提取边界条件]
    end

    subgraph 解释框架提取
        D4 --> D41[识别前言/总结]
        D41 --> D42[提取系统性观点]
    end
```

### 4.3 数据库ER图

```mermaid
erDiagram
    USER ||--o{ LEARNING_RECORD : has
    BOOK ||--o{ TERMINOLOGY : has
    BOOK ||--o{ SCHEMA : has
    BOOK ||--o{ MENTAL_MODEL : has
    BOOK ||--o{ INTERPRETATION_FRAMEWORK : has
    BOOK ||--o{ CHAPTER_VECTOR : has
    BOOK ||--o{ TOPIC : relates
    HOT_TOPIC ||--o{ TOPIC : generates
    TOPIC ||--o{ ARTICLE : generates
    ARTICLE ||--o{ DISTRIBUTION_LOG : has
    ARTICLE ||--o{ FEEDBACK_DATA : has

    USER {
        int id PK
        string username
        string email
        string password_hash
        string role
        datetime created_at
    }

    BOOK {
        int id PK
        string title
        string author
        string isbn
        string cover_url
        string summary
        int total_chapters
        string status
        string vector_status
        datetime created_at
    }

    TERMINOLOGY {
        int id PK
        int book_id FK
        string term
        string definition
        string first_defined_chapter
        int occurrence_count
        json related_terms
    }

    SCHEMA {
        int id PK
        int book_id FK
        string name
        string description
        text code_pattern
        json occurrence_locations
        int recurrence_count
    }

    MENTAL_MODEL {
        int id PK
        int book_id FK
        string name
        text input_description
        text processing_steps
        text output_description
        text side_effects
        text boundary_conditions
        string chapter_reference
    }

    INTERPRETATION_FRAMEWORK {
        int id PK
        int book_id FK
        string name
        string scope
        text content
        string location
        string chapter_reference
    }

    CHAPTER_VECTOR {
        int id PK
        int book_id FK
        string chapter_number
        string chapter_title
        bigint vector_id
        string milvus_collection
        int chunk_count
    }

    HOT_TOPIC {
        int id PK
        string topic
        string source
        int heat_score
        json related_terms
        string status
    }

    TOPIC {
        int id PK
        string title
        string type
        string source
        int related_book_id FK
        int related_topic_id FK
        string status
        int priority
    }

    ARTICLE {
        int id PK
        int topic_id FK
        string title
        text content
        json outline
        string status
        int word_count
    }

    LEARNING_RECORD {
        int id PK
        int user_id FK
        int book_id FK
        string element_type
        int element_id
        string status
        int review_count
        datetime next_review_date
        datetime last_reviewed_at
    }

    DISTRIBUTION_LOG {
        int id PK
        string content_type
        int content_id
        string platform
        string status
        string external_id
        text error_message
        datetime distributed_at
    }

    FEEDBACK_DATA {
        int id PK
        string content_type
        int content_id
        int views
        int likes
        int comments
        int shares
        date collected_at
    }
```

### 4.4 前端页面结构

```mermaid
graph TB
    subgraph Pages["页面路由"]
        Home[首页/仪表盘]
        Books[书籍列表]
        BookDetail[书籍详情]
        Learning[学习中心]
        HotTopics[热点追踪]
        Selection[选题策划]
        Content[内容创作]
        Distribution[分发管理]
        Feedback[数据反馈]
        Settings[系统设置]
    end

    subgraph Components["核心组件"]
        C1[知识卡片]
        C2[学习路径]
        C3[热点图表]
        C4[选题看板]
        C5[富文本编辑器]
        C6[数据大屏]
    end

    Home --> Books
    Books --> BookDetail
    Home --> Learning
    Home --> HotTopics
    Home --> Selection
    Selection --> Content
    Content --> Distribution
    Distribution --> Feedback

    BookDetail --> C1
    Learning --> C2
    HotTopics --> C3
    Selection --> C4
    Content --> C5
    Feedback --> C6
```

---

## 五、数据模型

### 5.1 核心实体

#### Book（书籍）
- id: 主键
- title: 标题
- author: 作者
- isbn: ISBN
- cover_url: 封面URL
- summary: 摘要
- total_chapters: 总章节数
- status: 状态（pending/processing/completed/failed）
- vector_status: 向量化状态

#### Terminology（术语表）
- id: 主键
- book_id: 书籍ID
- term: 术语
- definition: 定义
- first_defined_chapter: 首次定义章节
- occurrence_count: 出现次数
- related_terms: 相关术语（JSON）

#### Schema（图式）
- id: 主键
- book_id: 书籍ID
- name: 名称
- description: 描述
- code_pattern: 代码模式
- occurrence_locations: 出现位置（JSON）
- recurrence_count: 重复次数

#### MentalModel（心智模型）
- id: 主键
- book_id: 书籍ID
- name: 名称
- input_description: 输入描述
- processing_steps: 处理步骤
- output_description: 输出描述
- side_effects: 副作用
- boundary_conditions: 边界条件
- chapter_reference: 章节引用

#### InterpretationFramework（解释框架）
- id: 主键
- book_id: 书籍ID
- name: 名称
- scope: 范围（entire_book/chapter/section）
- content: 内容
- location: 位置（preface/introduction/summary/conclusion）
- chapter_reference: 章节引用

---

## 六、快速开始

### 6.1 环境要求

- Node.js 18+
- Python 3.11+
- MySQL 8.0+
- Milvus 2.3+
- Redis 7+

### 6.2 后端启动

```bash
cd backend

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows

# 安装依赖
pip install -r requirements.txt

# 复制环境变量
cp .env.example .env
# 编辑 .env 填写配置

# 运行数据库迁移
alembic upgrade head

# 启动服务
uvicorn app.main:app --reload
```

### 6.3 前端启动

```bash
cd frontend

# 安装依赖
npm install

# 复制环境变量
cp .env.example .env

# 启动开发服务器
npm run dev
```

### 6.4 Docker部署

```bash
docker-compose up -d
```

---

## 七、常见问题

### Q1: 如何添加新书籍？

通过POST /api/books接口添加书籍，支持PDF、TXT、EPUB等格式。

### Q2: 知识提取需要多长时间？

根据书籍字数和复杂度，一般需要5-30分钟。可以在书籍详情页查看处理进度。

### Q3: 支持哪些向量检索方式？

支持余弦相似度、欧氏距离、L2距离等多种检索方式。

### Q4: 如何自定义知识提取规则？

可以在agents/knowledge_extractor.py中修改提示词模板。

---

## 八、后续计划

- v1.0: 完成基础框架和核心功能
- v1.1: 增加多模态内容生成
- v1.2: 完善数据分析和报表功能
- v2.0: 支持自定义工作流
- v2.1: 增加插件系统

---

## 九、贡献指南

欢迎提交Pull Request或Issue。请确保代码符合项目规范并通过测试。

---

## 十、许可证

MIT License
