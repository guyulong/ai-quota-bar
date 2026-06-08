# AI Quota Bar

> Codex 本地 Token 菜单栏监控 / macOS menu bar Codex token usage monitor

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-green.svg)](https://www.python.org/)
[![macOS](https://img.shields.io/badge/platform-macOS-lightgrey.svg)](https://www.apple.com/macos/)

---

[English](#english) | [中文](#中文)

---

## 中文

### 简介

AI Quota Bar 是一个轻量级 macOS 菜单栏应用，读取 Codex CLI 本地 SQLite 数据库（`~/.codex/state_5.sqlite`），在菜单栏实时显示 Codex 的总 Token 用量和会话数量。

### 功能特点

- 🖥️ **常驻菜单栏** — 不占 Dock，轻量运行
- ⚡ **Token 用量** — 显示 Codex 累计 Token 使用量（自动格式化为 K/M）
- 📊 **会话统计** — 显示 Codex 总会话数
- 🔄 **自动刷新** — 每 5 分钟自动更新数据
- 🚫 **无需 API Key** — 直接读取本地 SQLite，无需网络请求

### 截图

```
菜单栏显示:  ⚡ 1.2M

点击展开:
  ⚡ Codex: 1.2M tokens
  📊 42 个会话
  ─────────────
  🔄 22:30:15
  ─────────────
  刷新
  退出
```

### 安装

```bash
# 1. 克隆项目
git clone https://github.com/guyulong/ai-quota-bar.git
cd ai-quota-bar

# 2. 安装依赖
pip install rumps

# 3. 运行
python app.py
```

### 开机自启

```bash
# 方法1: 使用 launchctl
# 创建 plist 文件放入 ~/Library/LaunchAgents/

# 方法2: 系统设置 → 通用 → 登录项 → 添加 python app.py
```

---

## English

### Overview

AI Quota Bar is a lightweight macOS menu bar app that reads the Codex CLI local SQLite database (`~/.codex/state_5.sqlite`) and displays total token usage and session count in real time.

### Features

- 🖥️ **Lives in menu bar** — no Dock icon, minimal resource usage
- ⚡ **Token usage** — shows cumulative Codex token consumption (auto-formatted as K/M)
- 📊 **Session count** — displays total Codex session count
- 🔄 **Auto-refresh** — updates every 5 minutes automatically
- 🚫 **No API keys needed** — reads local SQLite directly, no network requests

### Installation

```bash
# Clone
git clone https://github.com/guyulong/ai-quota-bar.git
cd ai-quota-bar

# Install dependency
pip install rumps

# Run
python app.py
```

### How It Works

- Reads the Codex CLI local database at `~/.codex/state_5.sqlite`
- Queries the `threads` table for total token count and session count
- Displays formatted token count in the macOS menu bar
- Auto-refreshes every 5 minutes via `rumps.Timer`

---

## License

[MIT](LICENSE) © AI Token Tools
