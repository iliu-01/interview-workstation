# 面试工作台 (Interview Workbench)

求职投递追踪看板 —— 管理投递流程，从"待投递"拖到"Offer"。

---

## 目录

- [项目概述](#项目概述)
- [技术栈](#技术栈)
- [环境要求](#环境要求)
- [快速开始](#快速开始)
- [项目结构](#项目结构)
- [启动与关闭](#启动与关闭)
- [架构说明](#架构说明)
- [API 接口](#api-接口)
- [数据库](#数据库)
- [设计系统](#设计系统)
- [常见开发任务](#常见开发任务)
- [故障排查](#故障排查)

---

## 项目概述

一个多用户看板应用，用户注册后创建投递卡片（公司、岗位、薪资、链接、备注），通过**拖拽**在不同状态列之间流转卡片：

```
待投递 → 已投递 → 面试中 → Offer
```

三个页面：登录注册页 + 看板页 + 后台管理页。首个注册用户自动成为管理员，可管理所有用户。

---

## 技术栈

| 层 | 技术 | 说明 |
|---|------|------|
| 前端框架 | Vue 3 (Composition API) | `<script setup>` 语法 |
| 构建 | Vite 5 | 开发服务器 + 打包 |
| 路由 | Vue Router 4 | 含导航守卫 |
| 状态管理 | Pinia | 2 个 store |
| HTTP | Axios | 拦截器自动带 token |
| 拖拽 | HTML5 Drag & Drop | 原生，零依赖 |
| 样式 | CSS Variables | 全局设计系统 |
| 后端 | FastAPI (Python) | 异步 Web 框架 |
| ORM | SQLAlchemy 2.0 | Declarative 风格 |
| 数据库 | SQLite | 单文件，免安装 |
| 鉴权 | JWT + bcrypt | 7 天过期 |

---

## 环境要求

- **Node.js** ≥ 18
- **Python** ≥ 3.8
- **npm**（随 Node.js 自带）
- **pip**（随 Python 自带）

---

## 快速开始

### 1. 克隆项目

```bash
cd E:/testEnvs/project1/interview-workbench
```

### 2. 安装后端依赖

```bash
cd backend
pip install -r requirements.txt
```

### 3. 安装前端依赖

```bash
cd frontend
npm install
```

### 4. 启动后端

打开一个终端：

```bash
cd backend
uvicorn main:app --reload --port 8000
```

看到 `Uvicorn running on http://127.0.0.1:8000` 即启动成功。

### 5. 启动前端

打开另一个终端：

```bash
cd frontend
npm run dev
```

看到 `VITE ready in xxx ms → http://localhost:5173/` 即启动成功。

### 6. 打开浏览器

访问 **http://localhost:5173**，注册一个账号即可使用。

API 文档访问 **http://localhost:8000/docs**（FastAPI 自动生成 Swagger）。

---

## 项目结构

```
interview-workbench/
├── README.md                    # 本文件
├── .gitignore
│
├── backend/                     # Python 后端
│   ├── main.py                  # FastAPI 入口，CORS，路由注册
│   ├── database.py              # SQLAlchemy 引擎 + session 工厂
│   ├── models.py                # ORM 模型：User, Application
│   ├── schemas.py               # Pydantic 请求/响应模型
│   ├── auth.py                  # JWT 生成/验证 + bcrypt 密码 + 依赖注入
│   ├── requirements.txt         # Python 依赖
│   └── routers/
│       ├── __init__.py
│       ├── auth_router.py       # POST /api/auth/register, /login
│       ├── app_router.py        # CRUD /api/applications
│       └── admin_router.py      # GET/DELETE /api/admin/users（仅管理员）
│
├── frontend/                    # Vue 3 前端
│   ├── index.html               # HTML 入口 + 字体引入
│   ├── package.json             # Node 依赖
│   ├── vite.config.js           # Vite 配置 + /api 代理
│   └── src/
│       ├── main.js              # Vue 应用入口
│       ├── App.vue              # 根组件
│       ├── router/index.js      # 路由定义 + 导航守卫
│       ├── api/index.js         # Axios 实例 + 拦截器
│       ├── stores/
│       │   ├── auth.js          # 登录/注册/登出
│       │   └── applications.js  # 卡片 CRUD + 乐观更新 + 拖拽
│       ├── styles/
│       │   └── global.css       # 全局设计系统（CSS 变量）
│       ├── views/
│       │   ├── LoginPage.vue    # 登录/注册页
│       │   ├── BoardPage.vue    # 看板主页
│       │   └── AdminPage.vue    # 后台管理页（仅管理员）
│       └── components/
│           ├── AppHeader.vue    # 顶部导航栏
│           ├── KanbanBoard.vue  # 看板容器 + 拖拽逻辑
│           ├── KanbanColumn.vue # 单列（含拖放区域）
│           ├── KanbanCard.vue   # 单张卡片（可拖拽）
│           ├── CardFormModal.vue    # 新建/编辑弹窗
│           └── CardDetailModal.vue  # 详情弹窗
│
└── docs/
    ├── STYLE_GUIDE.md           # 样式遵循文档
    └── superpowers/
        ├── specs/               # 设计文档
        └── plans/               # 实现计划
```

---

## 启动与关闭

### 后端

```bash
# 启动（在 backend/ 目录下）
uvicorn main:app --reload --port 8000

# 关闭：在终端窗口按 Ctrl + C
```

`--reload` 表示文件改动后自动重启，开发时必加。

### 前端

```bash
# 启动（在 frontend/ 目录下）
npm run dev

# 关闭：在终端窗口按 Ctrl + C
```

### 端口占用处理

```bash
# 查谁占了 8000 端口
netstat -ano | grep 8000

# 强制关闭（Windows）
taskkill /PID <进程号>
```

---

## 架构说明

### 前端组件树

```
App.vue
├── LoginPage.vue              路由 /login
│   （表单内置于组件，无子组件）
│
├── BoardPage.vue              路由 /board
│   ├── AppHeader.vue           顶部栏（logo + 看板/管理导航 + 用户名 + 退出）
│   ├── KanbanBoard.vue         看板容器
│   │   └── KanbanColumn.vue ×4  状态列
│   │       └── KanbanCard.vue   投递卡片
│   ├── CardFormModal.vue       新建/编辑弹窗
│   └── CardDetailModal.vue     详情弹窗（含编辑和删除）
│
└── AdminPage.vue              路由 /admin
    ├── AppHeader.vue           顶部栏
    └── 用户表格 + 删除（仅管理员可见）
```

### 组件通信方式

| 场景 | 方式 |
|------|------|
| 跨组件共享数据 | Pinia Store（`useAuthStore`, `useApplicationsStore`） |
| 父子传值 | props down, emits up |
| 路由跳转 | `useRouter().push()` |
| 跨页面状态 | localStorage + Pinia state |

### 鉴权流程

```
登录 → POST /api/auth/login → JWT token
                                   ↓
                          localStorage.setItem("token")
                                   ↓
                    axios 拦截器自动带 Authorization header
                                   ↓
                    router.beforeEach 检查 token 决定跳转
                                   ↓
                    后端 get_current_user() 依赖注入验证
```

### 乐观更新

拖拽 / 创建 / 编辑卡片时，**先更新界面，再发 API**：

1. 立即修改 Pinia state → UI 瞬间响应
2. 发 API 请求
3. 成功 → 用服务器返回数据校正
4. 失败 → 回滚到修改前的状态

这比传统"等 API 返回再刷新"体验好很多。

---

## API 接口

| 方法 | 路径 | 说明 | 需鉴权 |
|------|------|------|--------|
| POST | `/api/auth/register` | 注册 | 否 |
| POST | `/api/auth/login` | 登录 | 否 |
| GET | `/api/applications` | 获取当前用户全部投递 | 是 |
| POST | `/api/applications` | 创建投递 | 是 |
| PUT | `/api/applications/:id` | 更新投递 | 是 |
| DELETE | `/api/applications/:id` | 删除投递 | 是 |
| GET | `/api/admin/users` | 获取全部用户列表 | 是（需 admin） |
| DELETE | `/api/admin/users/:id` | 删除指定用户 | 是（需 admin） |
| GET | `/api/health` | 健康检查 | 否 |

完整文档：启动后端后访问 **http://localhost:8000/docs**

### 管理员机制

**首位注册用户自动成为管理员**（`role = "admin"`）。后续注册的用户均为普通用户（`role = "user"`）。

管理员在顶部导航栏会看到「管理」入口，可查看所有用户列表并删除用户（不能删除自己）。

### 投递对象字段

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| company | string | 是 | 公司名称 |
| position | string | 是 | 岗位名称 |
| status | string | 否 | wishlist / applied / interview / offer |
| salary | string | 否 | 薪资描述 |
| url | string | 否 | 投递链接 |
| notes | string | 否 | 备注 |

---

## 数据库

SQLite 单文件 `backend/workbench.db`，项目启动时自动创建。两张表：

### users

| 列 | 类型 | 说明 |
|----|------|------|
| id | INTEGER PK | 自增 |
| username | VARCHAR(50) UNIQUE | 用户名 |
| password | VARCHAR(255) | bcrypt 哈希 |
| role | VARCHAR(20) | admin / user，默认 user |
| created_at | DATETIME | UTC |

### applications

| 列 | 类型 | 说明 |
|----|------|------|
| id | INTEGER PK | 自增 |
| user_id | INTEGER FK | 关联 users.id，级联删除 |
| company | VARCHAR(100) | |
| position | VARCHAR(100) | |
| status | VARCHAR(20) | 默认 wishlist |
| salary | VARCHAR(50) | |
| notes | TEXT | |
| url | VARCHAR(500) | |
| created_at | DATETIME | UTC |

### 重置数据库

数据库文件已加入 `.gitignore`，直接删掉 `backend/workbench.db`，重启后端即自动重建：

```bash
rm backend/workbench.db
# 重启 uvicorn，表会自动创建
```

---

## 设计系统

详见 `docs/STYLE_GUIDE.md`。

**设计方向**：Warm Noir（温暖暗夜）—— 深咖啡底色 + 琥珀金强调色 + Playfair Display / Crimson Text 衬线字体。

**核心规则**：所有组件通过 CSS 变量使用样式，不写硬编码色值。这意味着改变 `global.css` 中的 `:root` 变量就能换全站皮肤。

常用变量：
```css
--bg-page: #161310        /* 页面底色 */
--bg-card: #25211c        /* 卡片背景 */
--accent: #d4a053         /* 强调色（按钮、链接） */
--text-primary: #e8e0d5   /* 主文字 */
--border: #332e28         /* 边框 */
```

---

## 常见开发任务

### 添加新的投递状态

1. **前端** `stores/applications.js`：在 `COLUMNS` 数组里加一项
   ```js
   { id: "new_status", title: "新状态名" }
   ```
2. **前端** `components/CardDetailModal.vue`：在 `columnMap` 和 `colorMap` 里加映射
3. **前端** `styles/global.css`：加对应的 `--status-xxx` CSS 变量（可选）
4. 数据库无 schema 变更，status 只是字符串

### 修改后端 API

1. 定义 Pydantic schema（`backend/schemas.py`）
2. 写路由处理函数（`backend/routers/` 下新建或追加）
3. 在 `backend/main.py` 中 `app.include_router()`
4. 重启 uvicorn（`--reload` 模式下自动）

### 添加新页面

1. 创建 `src/views/NewPage.vue`
2. 在 `src/router/index.js` 中加路由
3. 如需鉴权，路由守卫已全局生效，已有 token 才能访问 `/login` 以外的页面

### 修改全局配色

1. 编辑 `frontend/src/styles/global.css` 中的 `:root` 变量
2. 刷新浏览器即可看到效果（Vite HMR 自动热更新）

### 新增 Pinia Store

1. 在 `frontend/src/stores/` 下新建 `.js` 文件
2. 在组件中 `import { useXxxStore } from "../stores/xxx"`
3. Pinia 已在 `main.js` 全局注册，不需要额外配置

---

## 故障排查

### 后端启动报端口占用

```
ERROR: [Errno 10048] address already in use
```

```bash
netstat -ano | grep 8000    # 查 PID
taskkill /PID <PID>         # 关闭占用进程
```

### 前端 Vite 报 "Cannot find module"

```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### 数据库文件损坏

```bash
rm backend/workbench.db
# 重启后端自动创建空库
```

### 登录后立即跳回登录页

说明 token 过期或无效。清除浏览器 localStorage 后重新注册/登录：

1. F12 打开开发者工具
2. Application → Local Storage → 删除 `token` 和 `user`
3. 刷新页面

### 前端页面空白，控制台报错

1. 确认后端已启动（`curl http://localhost:8000/api/health`）
2. 确认 Vite 代理配置正确（`vite.config.js` 中 `/api` → `localhost:8000`）
3. 查看浏览器控制台的 Network 面板，找具体的报错请求

---

## License

MIT
