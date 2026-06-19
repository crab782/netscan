# 计划：更新AGENTS.md文档

## 目标
创建或更新 `AGENTS.md` 文件，描述项目的架构分层、技术栈、功能模块等内容，供AI助手参考。

## 实现步骤

### 步骤1：创建AGENTS.md文件
在项目根目录 `d:\py\wifiscan\` 创建 `AGENTS.md` 文件。

### 步骤2：编写文档内容
文档应包含以下章节：

1. **项目概述**
   - 项目名称：WiFi扫描设备检测系统
   - 项目定位：跨平台桌面工具，用于扫描局域网在线设备
   - 目标平台：Windows、Linux、macOS

2. **技术栈**
   - 后端：FastAPI + SQLAlchemy + SQLite + APScheduler
   - 前端：React 18 + Vite + Tailwind CSS v4 + shadcn/ui
   - 打包：PyInstaller

3. **架构分层**
   ```
   表现层 (Presentation Layer)
   ├── frontend/src/pages/     # 页面组件
   └── frontend/src/components/ # UI组件
   
   API层 (API Layer)
   └── backend/api/            # FastAPI路由
   
   业务逻辑层 (Service Layer)
   └── backend/services/       # 业务服务
   
   数据访问层 (Data Access Layer)
   ├── backend/models.py       # ORM模型
   └── backend/database.py     # 数据库连接
   
   基硎设施层 (Infrastructure Layer)
   ├── backend/config.py       # 配置管理
   └── nmap (外部工具)         # 网络扫描
   ```

4. **功能模块**
   - 扫描模块：调用nmap扫描网络
   - 设备模块：设备信息管理
   - 统计模块：数据统计展示
   - 定时任务模块：定时扫描调度

5. **API端点列表**
   - 扫描相关：POST /api/scan/start, GET /api/scan/status, GET /api/scan/history
   - 设备相关：GET /api/devices, GET /api/devices/{id}, PUT /api/devices/{id}
   - 统计相关：GET /api/stats/overview, GET /api/stats/trend

6. **数据库表结构**
   - devices：设备信息表
   - scans：扫描记录表
   - scan_results：扫描结果详情表

7. **开发指南**
   - 开发环境启动方式
   - 构建打包流程
   - 目录结构说明

## 预期输出
在 `d:\py\wifiscan\AGENTS.md` 创建完整的架构文档。
