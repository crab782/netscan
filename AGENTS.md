# WiFi扫描设备检测系统 - AGENTS.md

## 项目概述

**项目名称**：WiFi Scanner（WiFi扫描设备检测系统）

**项目定位**：跨平台桌面工具，用于扫描局域网在线设备，通过调用系统安装的nmap进行网络扫描，将结果存储到SQLite数据库，并通过Web界面展示统计数据。

**目标平台**：
- Windows（第一版本优先支持）
- Linux
- macOS

---

## 技术栈

### 后端技术栈

| 组件 | 技术 | 版本 | 说明 |
|------|------|------|------|
| Web框架 | FastAPI | >=0.100.0 | 现代异步框架，自动生成API文档 |
| ORM | SQLAlchemy | >=2.0.0 | 成熟的Python ORM |
| 数据库 | SQLite | - | 跨平台嵌入式数据库 |
| 定时任务 | APScheduler | >=3.10.0 | 纯Python定时调度器 |
| 配置管理 | pydantic-settings | >=2.0.0 | 类型安全的配置管理 |
| 系统调用 | subprocess | 内置 | 执行nmap命令 |
| ASGI服务器 | uvicorn | >=0.23.0 | 高性能ASGI服务器 |

### 前端技术栈

| 组件 | 技术 | 版本 | 说明 |
|------|------|------|------|
| 框架 | React | 18 | 现代化前端框架 |
| 构建工具 | Vite | 8 | 快速开发构建 |
| 语言 | TypeScript | 5 | 类型安全 |
| CSS框架 | Tailwind CSS | 4 | 原子化CSS |
| UI组件库 | shadcn/ui | - | 基于Radix UI的组件库 |
| 路由 | react-router-dom | 6 | 客户端路由 |
| 图标 | lucide-react | - | 图标库 |

### 打包部署

| 组件 | 技术 | 说明 |
|------|------|------|
| 打包工具 | PyInstaller | 打包Python为可执行文件 |
| 运行方式 | 本地运行 | 直接调用系统nmap |
| 交付形式 | 绿色版 | 单文件夹，包含所有依赖 |

---

## 架构分层

```
┌─────────────────────────────────────────────────────────────┐
│                    表现层 (Presentation Layer)               │
│  frontend/src/pages/        - 页面组件 (Dashboard, Devices)  │
│  frontend/src/components/   - UI组件 (Layout, Button, Card)  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                       API层 (API Layer)                      │
│  backend/api/scan.py        - 扫描相关API                    │
│  backend/api/devices.py     - 设备管理API                    │
│  backend/api/stats.py       - 统计数据API                    │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                   业务逻辑层 (Service Layer)                  │
│  backend/services/nmap_scanner.py - nmap调用与XML解析        │
│  backend/services/scheduler.py    - 定时任务管理             │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                  数据访问层 (Data Access Layer)               │
│  backend/models.py          - SQLAlchemy ORM模型             │
│  backend/schemas.py         - Pydantic数据模型               │
│  backend/database.py        - 数据库连接与初始化             │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                   基硎设施层 (Infrastructure)                 │
│  backend/config.py          - 配置管理 (nmap路径、网络配置)   │
│  backend/main.py            - 应用入口                       │
│  nmap (外部工具)            - 网络扫描工具                   │
│  SQLite (数据库文件)        - 数据持久化                     │
└─────────────────────────────────────────────────────────────┘
```

---

## 功能模块

### 1. 扫描模块 (Scan Module)
- **位置**：`backend/services/nmap_scanner.py`, `backend/api/scan.py`
- **功能**：
  - 调用系统nmap进行网络扫描
  - 解析nmap XML输出
  - 自动检测本地网络范围
  - 支持手动触发和定时触发

### 2. 设备模块 (Device Module)
- **位置**：`backend/models.py`, `backend/api/devices.py`
- **功能**：
  - 设备信息存储与查询
  - 设备在线状态管理
  - 设备备注功能

### 3. 统计模块 (Stats Module)
- **位置**：`backend/api/stats.py`
- **功能**：
  - 设备总数统计
  - 在线设备统计
  - 扫描历史统计
  - 趋势数据展示

### 4. 定时任务模块 (Scheduler Module)
- **位置**：`backend/services/scheduler.py`
- **功能**：
  - 定时扫描调度
  - Cron表达式配置
  - 任务状态管理

---

## API端点列表

### 扫描相关 API

| 方法 | 路径 | 说明 | 请求体 | 响应体 |
|------|------|------|--------|--------|
| POST | /api/scan/start | 开始扫描 | `{network_range?: string}` | `Scan` |
| GET | /api/scan/status | 获取扫描状态 | - | `ScanStatus` |
| GET | /api/scan/history | 获取扫描历史 | `limit?, offset?` | `Scan[]` |
| GET | /api/scan/{id} | 获取扫描详情 | - | `ScanDetail` |

### 设备相关 API

| 方法 | 路径 | 说明 | 请求体 | 响应体 |
|------|------|------|--------|--------|
| GET | /api/devices | 获取设备列表 | `online_only?, limit?, offset?` | `Device[]` |
| GET | /api/devices/online | 获取在线设备 | - | `Device[]` |
| GET | /api/devices/{id} | 获取设备详情 | - | `Device` |
| PUT | /api/devices/{id} | 更新设备信息 | `{notes?, hostname?}` | `Device` |
| DELETE | /api/devices/{id} | 删除设备 | - | `{message}` |

### 统计相关 API

| 方法 | 路径 | 说明 | 请求体 | 响应体 |
|------|------|------|--------|--------|
| GET | /api/stats/overview | 获取总览统计 | - | `StatsOverview` |
| GET | /api/stats/trend | 获取趋势数据 | `days?` | `StatsTrend` |

### 健康检查

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/health | 健康检查端点 |

---

## 数据库表结构

### devices 表（设备信息）

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTO | 主键 |
| ip_address | VARCHAR(45) | INDEX | IP地址 |
| mac_address | VARCHAR(17) | INDEX, NULL | MAC地址 |
| hostname | VARCHAR(255) | NULL | 主机名 |
| vendor | VARCHAR(255) | NULL | 设备厂商 |
| first_seen | DATETIME | DEFAULT NOW | 首次发现时间 |
| last_seen | DATETIME | DEFAULT NOW | 最后在线时间 |
| is_online | BOOLEAN | DEFAULT TRUE | 是否在线 |
| notes | TEXT | NULL | 备注 |

### scans 表（扫描记录）

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTO | 主键 |
| scan_time | DATETIME | DEFAULT NOW | 扫描时间 |
| scan_type | VARCHAR(20) | DEFAULT 'manual' | 扫描类型 |
| network_range | VARCHAR(50) | NULL | 扫描网段 |
| devices_found | INTEGER | DEFAULT 0 | 发现设备数 |
| duration | INTEGER | NULL | 扫描耗时(秒) |
| status | VARCHAR(20) | DEFAULT 'running' | 状态 |

### scan_results 表（扫描结果详情）

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, AUTO | 主键 |
| scan_id | INTEGER | FK -> scans.id | 扫描记录ID |
| device_id | INTEGER | FK -> devices.id, NULL | 设备ID |
| ip_address | VARCHAR(45) | - | 扫描时IP |
| mac_address | VARCHAR(17) | NULL | 扫描时MAC |
| hostname | VARCHAR(255) | NULL | 扫描时主机名 |
| vendor | VARCHAR(255) | NULL | 扫描时厂商 |

---

---

## 目录结构（当前实现）

**说明**：项目采用 `backend/` 统一结构，代码量适中，维护简单。

```
wifiscan/
├── backend/                      # 后端代码（统一结构）
│   ├── main.py                   # FastAPI 应用入口
│   ├── config.py                 # 配置管理（nmap 路径、网络配置）
│   ├── database.py               # SQLite 数据库连接与初始化
│   ├── models.py                 # SQLAlchemy ORM 模型
│   │   - Device                  # 设备模型
│   │   - Scan                    # 扫描记录模型
│   │   └── ScanResult            # 扫描结果模型
│   ├── schemas.py                # Pydantic 数据模型（请求/响应）
│   ├── api/                      # API 路由层
│   │   ├── scan.py               # 扫描相关 API
│   │   │   - POST /api/scan/start
│   │   │   - GET /api/scan/status
│   │   │   - GET /api/scan/history
│   │   │   └── GET /api/scan/{id}
│   │   ├── devices.py            # 设备管理 API
│   │   │   - GET /api/devices
│   │   │   - GET /api/devices/{id}
│   │   │   - PUT /api/devices/{id}
│   │   │   └── DELETE /api/devices/{id}
│   │   └── stats.py              # 统计数据 API
│   │       - GET /api/stats/overview
│   │       └── GET /api/stats/trend
│   ├── services/                 # 业务逻辑层
│   │   ├── nmap_scanner.py       # nmap 调用与 XML 解析
│   │   │   - NmapScanner 类
│   │   │   - scan_network() 方法
│   │   │   └── parse_xml() 方法
│   │   └── scheduler.py          # APScheduler 定时任务封装
│   │       - ScanScheduler 类
│   │       └── Cron 调度管理
│   └── static/                   # 前端构建产物（生产环境）
│       ├── index.html
│       ├── assets/
│       │   ├── index-*.css
│       │   └── index-*.js
│       └── favicon.svg
│
├── frontend/                     # 前端代码（独立开发）
│   ├── src/
│   │   ├── components/           # React 组件
│   │   │   ├── ui/               # shadcn/ui 基础组件
│   │   │   │   ├── button.tsx
│   │   │   │   ├── card.tsx
│   │   │   │   ├── table.tsx
│   │   │   │   └── badge.tsx
│   │   │   └── Layout.tsx        # 页面布局组件
│   │   ├── pages/                # 页面组件
│   │   │   ├── Dashboard.tsx     # 仪表盘（统计数据）
│   │   │   ├── Devices.tsx       # 设备列表（表格展示）
│   │   │   └── History.tsx       # 扫描历史
│   │   ├── lib/                  # 工具函数
│   │   │   ├── api.ts            # API 请求封装
│   │   │   ├── hooks.ts          # React Hooks（自定义）
│   │   │   ├── types.ts          # TypeScript 类型定义
│   │   │   └── utils.ts          # 工具函数
│   │   ├── App.tsx               # 根组件（路由配置）
│   │   ├── main.tsx              # React 入口
│   │   └── index.css             # 全局样式（Tailwind）
│   ├── vite.config.ts            # Vite 配置（含 API 代理）
│   ├── tailwind.config.js        # Tailwind CSS 配置
│   ├── components.json           # shadcn/ui 配置
│   └── package.json              # 前端依赖
│
├── requirements.txt              # Python 依赖
├── 技术方案.md                    # 技术方案文档
└── AGENTS.md                     # 本文档
```

### 文件职责说明

| 文件 | 行数 | 职责 |
|------|------|------|
| `backend/main.py` | ~85 | FastAPI 应用、路由注册、静态文件托管 |
| `backend/config.py` | ~75 | 配置管理、nmap 路径查找、网络检测 |
| `backend/database.py` | ~35 | SQLite 连接、ORM 基类、会话管理 |
| `backend/models.py` | ~60 | 3 个 ORM 模型（Device, Scan, ScanResult） |
| `backend/schemas.py` | ~80 | Pydantic 模型（请求/响应类型） |
| `backend/services/nmap_scanner.py` | ~135 | nmap 调用、XML 解析、异步支持 |
| `backend/services/scheduler.py` | ~60 | APScheduler 封装、Cron 调度 |
| `backend/api/scan.py` | ~160 | 扫描 API（启动、状态、历史） |
| `backend/api/devices.py` | ~60 | 设备 CRUD API |
| `backend/api/stats.py` | ~50 | 统计 API（总览、趋势） |

**代码量统计**：
- 后端 Python 代码：~740 行
- 前端 TypeScript/TSX 代码：~600 行
- 总计：~1340 行

### 架构优势

当前结构的优势：

1. **结构简单** - 所有后端代码在 `backend/` 下，易于导航
2. **职责清晰** - `api/` 处理路由，`services/` 处理业务逻辑
3. **维护方便** - 代码量适中（<1500 行），单人维护无压力
4. **部署简单** - PyInstaller 打包配置简单
5. **开发高效** - import 路径短，修改影响范围小

### 未来扩展建议

当出现以下信号时考虑拆分：

- 单个文件超过 300 行
- 团队扩大到 3 人以上
- 需要添加复杂新功能（如告警、通知、报告生成）
- 测试覆盖率要求提高，需要独立测试模块

---

## 开发指南

### 环境要求

- Python 3.10+
- Node.js 18+
- nmap（系统安装）

### 开发环境启动

```bash
# 1. 安装后端依赖
pip install -r requirements.txt

# 2. 安装前端依赖
cd frontend
npm install

# 3. 启动后端 (终端1)
python -m backend.main

# 4. 启动前端开发服务器 (终端2)
cd frontend
npm run dev
```

### 访问地址

- 前端开发服务器：http://localhost:5173
- 后端API服务器：http://localhost:8000
- API文档：http://localhost:8000/docs

### 构建打包

```bash
# 1. 构建前端
cd frontend
npm run build

# 2. 复制前端产物到后端
cp -r dist/* ../backend/static/

# 3. 打包后端 (可选)
cd ..
pyinstaller wifiscan.spec
```

### 生产环境运行

```bash
# 直接运行后端（前端已集成）
python -m backend.main

# 浏览器自动打开 http://localhost:8000
```

---

## nmap调用说明

### 扫描命令

```bash
nmap -sn 192.168.1.0/24 -oX -
```

- `-sn`：Ping扫描，不进行端口扫描
- `-oX -`：输出XML格式到标准输出

### nmap路径查找优先级

1. 配置文件指定路径
2. PATH环境变量
3. Windows常见路径：`C:\Program Files\Nmap\nmap.exe`
4. Linux/macOS常见路径：`/usr/bin/nmap`, `/usr/local/bin/nmap`

---

## 注意事项

1. **杀软误报**：PyInstaller打包的程序可能被杀毒软件误报，可通过关闭UPX压缩、提供源码版解决

2. **nmap依赖**：系统必须安装nmap，程序启动时会检测nmap是否可用

3. **跨平台**：代码支持Windows/Linux/macOS，但第一版本优先支持Windows

4. **数据库位置**：SQLite数据库文件位于程序运行目录，名为 `wifiscan.db`
