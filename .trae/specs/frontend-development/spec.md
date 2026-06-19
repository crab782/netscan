# WiFi扫描系统前端开发 Spec

## Why
完成WiFi扫描设备检测系统的前端界面开发，使用React + Vite + shadcn/ui构建现代化的Web界面，展示设备列表、扫描状态和统计数据。

## What Changes
- 初始化React + Vite + TypeScript前端项目
- 配置Tailwind CSS和shadcn/ui组件库
- 实现设备列表页面、扫描控制、统计仪表盘
- 配置前端代理连接后端API
- 构建生产版本并集成到后端静态文件

## Impact
- Affected specs: 前端界面展示
- Affected code: frontend/目录下所有文件

## ADDED Requirements

### Requirement: 前端项目初始化
系统应提供基于React的前端应用，使用Vite构建，支持TypeScript类型检查。

#### Scenario: 项目结构
- **WHEN** 开发者查看frontend目录
- **THEN** 应包含标准的Vite + React + TypeScript项目结构

### Requirement: UI组件库
系统应使用shadcn/ui作为UI组件库，基于Tailwind CSS实现现代化界面。

#### Scenario: 组件可用
- **WHEN** 开发者需要UI组件
- **THEN** 可以使用shadcn/ui提供的Button、Card、Table等组件

### Requirement: 设备列表页面
系统应提供设备列表页面，展示所有扫描到的设备信息。

#### Scenario: 显示设备
- **WHEN** 用户访问设备列表页面
- **THEN** 显示设备IP、MAC、主机名、厂商、在线状态等信息

### Requirement: 扫描控制
系统应提供扫描控制功能，允许用户手动触发网络扫描。

#### Scenario: 开始扫描
- **WHEN** 用户点击扫描按钮
- **THEN** 调用后端API开始扫描，显示扫描状态

### Requirement: 统计仪表盘
系统应提供统计仪表盘，展示设备总数、在线设备数、扫描历史等信息。

#### Scenario: 显示统计
- **WHEN** 用户访问仪表盘
- **THEN** 显示总览统计数据和趋势图表
