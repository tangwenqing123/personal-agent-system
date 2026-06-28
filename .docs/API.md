# MindForge - API接口文档

## 一、接口概览

### 1.1 Base URL

```
开发环境: http://localhost:8000/api
生产环境: https://api.mindforge.com/api
```

### 1.2 认证方式

除公开接口外，所有接口需要在请求头中携带JWT Token：

```
Authorization: Bearer <token>
```

### 1.3 响应格式

#### 成功响应

```json
{
  "success": true,
  "data": { ... },
  "message": "操作成功"
}
```

#### 错误响应

```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "错误描述"
  }
}
```

### 1.4 状态码

| 状态码 | 说明 |
|--------|------|
| 200 | 成功 |
| 201 | 创建成功 |
| 204 | 删除成功 |
| 400 | 请求参数错误 |
| 401 | 未授权 |
| 403 | 禁止访问 |
| 404 | 资源不存在 |
| 500 | 服务器错误 |

---

## 二、认证接口

### 2.1 用户注册

```
POST /auth/register
```

**请求体：**

```json
{
  "username": "string",
  "email": "string",
  "password": "string"
}
```

**响应：**

```json
{
  "success": true,
  "data": {
    "id": 1,
    "username": "user1",
    "email": "user@example.com",
    "role": "user"
  }
}
```

### 2.2 用户登录

```
POST /auth/login
```

**请求体：**

```json
{
  "username": "string",
  "password": "string"
}
```

**响应：**

```json
{
  "success": true,
  "data": {
    "access_token": "eyJhbGciOiJIUzI1NiIs...",
    "token_type": "bearer",
    "expires_in": 86400
  }
}
```

### 2.3 获取当前用户

```
GET /auth/me
```

**响应：**

```json
{
  "success": true,
  "data": {
    "id": 1,
    "username": "user1",
    "email": "user@example.com",
    "role": "user",
    "created_at": "2026-06-12T10:00:00Z"
  }
}
```

---

## 三、书籍管理接口

### 3.1 添加书籍

```
POST /books
```

**请求体：**

```json
{
  "title": "string",
  "author": "string",
  "isbn": "string",
  "cover_url": "string",
  "summary": "string",
  "file_url": "string"
}
```

**响应：**

```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "深度学习",
    "author": "Ian Goodfellow",
    "status": "pending",
    "created_at": "2026-06-12T10:00:00Z"
  }
}
```

### 3.2 书籍列表

```
GET /books
```

**查询参数：**

| 参数 | 类型 | 说明 |
|------|------|------|
| page | int | 页码，默认1 |
| page_size | int | 每页数量，默认20 |
| status | string | 筛选状态 |
| keyword | string | 搜索关键词 |

**响应：**

```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": 1,
        "title": "深度学习",
        "author": "Ian Goodfellow",
        "cover_url": "https://...",
        "status": "completed",
        "total_terminologies": 100,
        "total_schemas": 20,
        "total_mental_models": 15,
        "total_frameworks": 5,
        "created_at": "2026-06-12T10:00:00Z"
      }
    ],
    "total": 100,
    "page": 1,
    "page_size": 20
  }
}
```

### 3.3 书籍详情

```
GET /books/{id}
```

**响应：**

```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "深度学习",
    "author": "Ian Goodfellow",
    "isbn": "978-0262035613",
    "cover_url": "https://...",
    "summary": "深度学习领域经典教材",
    "total_chapters": 28,
    "status": "completed",
    "vector_status": "completed",
    "created_at": "2026-06-12T10:00:00Z",
    "updated_at": "2026-06-12T12:00:00Z"
  }
}
```

### 3.4 更新书籍

```
PUT /books/{id}
```

**请求体：**

```json
{
  "title": "string",
  "author": "string",
  "summary": "string"
}
```

### 3.5 删除书籍

```
DELETE /books/{id}
```

### 3.6 触发知识提取

```
POST /books/{id}/process
```

**响应：**

```json
{
  "success": true,
  "data": {
    "task_id": "task_abc123",
    "status": "processing"
  }
}
```

### 3.7 获取处理进度

```
GET /books/{id}/process/status
```

**响应：**

```json
{
  "success": true,
  "data": {
    "status": "processing",
    "progress": {
      "terminology": 80,
      "schema": 60,
      "mental_model": 40,
      "framework": 20,
      "vector": 0
    },
    "total_terminologies": 100,
    "total_schemas": 20,
    "total_mental_models": 15,
    "total_frameworks": 5
  }
}
```

---

## 四、知识元素接口

### 4.1 获取术语表

```
GET /books/{id}/terminologies
```

**查询参数：**

| 参数 | 类型 | 说明 |
|------|------|------|
| page | int | 页码 |
| page_size | int | 每页数量 |
| keyword | string | 搜索关键词 |

**响应：**

```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": 1,
        "term": "神经网络",
        "definition": "受人脑启发的计算模型...",
        "first_defined_chapter": "第1章",
        "occurrence_count": 50,
        "related_terms": ["深度学习", "神经元", "激活函数"]
      }
    ],
    "total": 100
  }
}
```

### 4.2 获取图式

```
GET /books/{id}/schemas
```

**响应：**

```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": 1,
        "name": "前向传播",
        "description": "神经网络从输入到输出的计算过程",
        "code_pattern": "输入 -> 线性变换 -> 激活 -> 输出",
        "occurrence_locations": ["第3章", "第5章", "第8章"],
        "recurrence_count": 3
      }
    ],
    "total": 20
  }
}
```

### 4.3 获取心智模型

```
GET /books/{id}/mental-models
```

**响应：**

```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": 1,
        "name": "梯度下降",
        "input_description": "损失函数和当前参数",
        "processing_steps": "计算梯度 -> 更新参数 -> 迭代",
        "output_description": "最优参数",
        "side_effects": "可能陷入局部最优",
        "boundary_conditions": "学习率过大时不收敛",
        "chapter_reference": "第4章"
      }
    ],
    "total": 15
  }
}
```

### 4.4 获取解释框架

```
GET /books/{id}/frameworks
```

**响应：**

```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": 1,
        "name": "深度学习的三次浪潮",
        "scope": "entire_book",
        "content": "第一波：感知机...第二波：反向传播...",
        "location": "preface",
        "chapter_reference": null
      }
    ],
    "total": 5
  }
}
```

### 4.5 向量语义搜索

```
POST /books/{id}/search
```

**请求体：**

```json
{
  "query": "什么是反向传播算法？",
  "top_k": 5
}
```

**响应：**

```json
{
  "success": true,
  "data": {
    "results": [
      {
        "chunk_id": 1,
        "chunk_text": "反向传播是...",
        "chapter": "第4章",
        "score": 0.95
      }
    ]
  }
}
```

---

## 五、学习接口

### 5.1 获取学习路径

```
GET /learning/path/{book_id}
```

**响应：**

```json
{
  "success": true,
  "data": {
    "book_id": 1,
    "book_title": "深度学习",
    "elements": [
      {
        "type": "terminology",
        "id": 1,
        "title": "神经网络",
        "order": 1,
        "dependencies": []
      },
      {
        "type": "mental_model",
        "id": 1,
        "title": "梯度下降",
        "order": 2,
        "dependencies": ["terminology_1"]
      }
    ],
    "total_elements": 140
  }
}
```

### 5.2 获取今日学习

```
GET /learning/today
```

**响应：**

```json
{
  "success": true,
  "data": {
    "review_items": [
      {
        "element_type": "terminology",
        "element_id": 1,
        "title": "神经网络",
        "due_date": "2026-06-12",
        "review_count": 2
      }
    ],
    "new_items": [
      {
        "element_type": "schema",
        "element_id": 1,
        "title": "前向传播"
      }
    ]
  }
}
```

### 5.3 提交复习

```
POST /learning/review
```

**请求体：**

```json
{
  "element_type": "terminology",
  "element_id": 1,
  "result": "correct" // correct, incorrect, skip
}
```

### 5.4 学习统计

```
GET /learning/stats
```

**响应：**

```json
{
  "success": true,
  "data": {
    "total_learned": 50,
    "total_mastered": 30,
    "total_reviewing": 20,
    "streak_days": 7,
    "this_week": {
      "new_count": 10,
      "review_count": 30,
      "accuracy": 0.85
    }
  }
}
```

---

## 六、热点接口

### 6.1 获取热点列表

```
GET /topics/hot
```

**查询参数：**

| 参数 | 类型 | 说明 |
|------|------|------|
| page | int | 页码 |
| page_size | int | 每页数量 |
| category | string | 分类筛选 |
| days | int | 最近天数，默认7 |

**响应：**

```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": 1,
        "topic": "GPT-5发布",
        "heat_score": 9800,
        "category": "大模型",
        "related_terms": ["OpenAI", "多模态"],
        "trend": "up",
        "source": "知乎",
        "created_at": "2026-06-12T10:00:00Z"
      }
    ],
    "total": 100
  }
}
```

### 6.2 追踪新热点

```
POST /topics/track
```

**请求体：**

```json
{
  "topic": "string",
  "source": "string"
}
```

---

## 七、选题接口

### 7.1 创建选题

```
POST /selection/create
```

**请求体：**

```json
{
  "title": "深度学习中的梯度下降算法详解",
  "type": "article",
  "source": "knowledge_base",
  "related_book_id": 1,
  "related_topic_id": 1,
  "priority": 1
}
```

### 7.2 选题列表

```
GET /selection
```

**查询参数：**

| 参数 | 类型 | 说明 |
|------|------|------|
| status | string | 状态筛选 |
| type | string | 类型筛选 |
| page | int | 页码 |

**响应：**

```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": 1,
        "title": "深度学习中的梯度下降算法详解",
        "type": "article",
        "source": "knowledge_base",
        "status": "draft",
        "priority": 1,
        "related_book_title": "深度学习",
        "related_topic_title": "梯度下降",
        "created_at": "2026-06-12T10:00:00Z"
      }
    ],
    "total": 50
  }
}
```

### 7.3 审批选题

```
PUT /selection/{id}/approve
```

**请求体：**

```json
{
  "approved": true,
  "comment": "选题通过"
}
```

### 7.4 更新选题状态

```
PUT /selection/{id}/status
```

**请求体：**

```json
{
  "status": "in_progress"
}
```

---

## 八、内容接口

### 8.1 生成文章

```
POST /content/article
```

**请求体：**

```json
{
  "topic_id": 1,
  "outline": ["简介", "原理", "实践", "总结"],
  "style": "technical"
}
```

**响应：**

```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "深度学习中的梯度下降算法详解",
    "content": "## 简介\n\n梯度下降是...",
    "word_count": 5000,
    "status": "draft"
  }
}
```

### 8.2 生成图片

```
POST /content/image
```

**请求体：**

```json
{
  "prompt": "神经网络结构示意图",
  "style": "technical_diagram",
  "size": "1024x1024"
}
```

### 8.3 生成视频脚本

```
POST /content/video
```

**请求体：**

```json
{
  "topic_id": 1,
  "duration": 300,
  "style": "educational"
}
```

### 8.4 保存内容

```
PUT /content/{type}/{id}
```

**请求体：**

```json
{
  "title": "string",
  "content": "string"
}
```

---

## 九、分发接口

### 9.1 分发内容

```
POST /distribute/{content_type}/{id}
```

**请求体：**

```json
{
  "platforms": ["wechat", "zhihu", "weibo"],
  "schedule_time": "2026-06-12T18:00:00Z"
}
```

**响应：**

```json
{
  "success": true,
  "data": {
    "tasks": [
      {
        "platform": "wechat",
        "status": "pending",
        "task_id": "task_1"
      }
    ]
  }
}
```

### 9.2 分发状态

```
GET /distribute/status/{task_id}
```

**响应：**

```json
{
  "success": true,
  "data": {
    "task_id": "task_1",
    "platform": "wechat",
    "status": "success",
    "external_id": "xxx",
    "published_at": "2026-06-12T18:00:00Z"
  }
}
```

### 9.3 分发历史

```
GET /distribute/history
```

**查询参数：**

| 参数 | 类型 | 说明 |
|------|------|------|
| content_type | string | 内容类型 |
| platform | string | 平台 |
| page | int | 页码 |

---

## 十、数据反馈接口

### 10.1 数据分析

```
GET /feedback/analytics
```

**查询参数：**

| 参数 | 类型 | 说明 |
|------|------|------|
| start_date | string | 开始日期 |
| end_date | string | 结束日期 |

**响应：**

```json
{
  "success": true,
  "data": {
    "overview": {
      "total_articles": 50,
      "total_views": 100000,
      "total_likes": 5000,
      "total_comments": 1000,
      "total_shares": 500
    },
    "trend": [
      {
        "date": "2026-06-12",
        "views": 10000,
        "likes": 500,
        "comments": 100
      }
    ]
  }
}
```

### 10.2 内容效果

```
GET /feedback/performance/{content_type}/{id}
```

**响应：**

```json
{
  "success": true,
  "data": {
    "content_id": 1,
    "views": 10000,
    "likes": 500,
    "comments": 100,
    "shares": 50,
    "platforms": [
      {
        "platform": "wechat",
        "views": 6000,
        "likes": 300
      }
    ]
  }
}
```

### 10.3 学习效果

```
GET /feedback/learning
```

**响应：**

```json
{
  "success": true,
  "data": {
    "books": [
      {
        "book_id": 1,
        "book_title": "深度学习",
        "learned_elements": 50,
        "mastered_elements": 30,
        "completion_rate": 0.36
      }
    ],
    "total_mastery": 0.5
  }
}
```

---

## 十一、错误码

| 错误码 | 说明 |
|--------|------|
| AUTH_001 | 用户名已存在 |
| AUTH_002 | 邮箱已存在 |
| AUTH_003 | 用户名或密码错误 |
| AUTH_004 | Token已过期 |
| AUTH_005 | 无效的Token |
| BOOK_001 | 书籍不存在 |
| BOOK_002 | 书籍处理中 |
| BOOK_003 | 知识提取失败 |
| LEARNING_001 | 学习记录不存在 |
| SELECTION_001 | 选题不存在 |
| CONTENT_001 | 内容生成失败 |
| DISTRIBUTE_001 | 分发失败 |
| COMMON_001 | 参数错误 |
| COMMON_002 | 服务器错误 |

---

## 文档版本

| 日期 | 版本 | 更新内容 |
|------|------|----------|
| 2026-06-12 | v1.0 | 初始版本 |
