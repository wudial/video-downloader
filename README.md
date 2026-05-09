# video-downloader

全平台视频下载 Skill，专为 [WorkBuddy](https://www.workbuddy.ai) 设计。

支持 YouTube、Bilibili、Twitter/X、抖音等主流平台，自动提取标题、智能简化文件名、去重防冲突，下载的视频保存到指定目录。

## ✨ 功能特性

- 🌐 **全平台支持** — 基于 yt-dlp，支持数百个视频网站
- 🔤 **智能标题处理** — 繁体转简体、英文翻译、超长标题自动简化至 10 字以内
- 🔍 **自动查重** — 下载前检查同名文件，防止重复下载
- 🎬 **最高画质** — 自动合并最佳视频流+最佳音频流（需 ffmpeg）
- 📝 **UTF-8 安全** — 内置 Python 脚本，中文标题零乱码

## 📦 依赖环境

使用前请确保以下工具已在 PATH 中可用：

| 工具 | 用途 | Windows 安装 | macOS 安装 |
|------|------|-------------|-----------|
| `python` | 运行标题提取脚本 | 自带或 [python.org](https://python.org) | `brew install python` |
| `yt-dlp` | 视频下载核心 | `pip install yt-dlp` 或 `winget install yt-dlp` | `brew install yt-dlp` |
| `deno` | YouTube JS 运行时 | `winget install DenoLand.Deno` | `brew install deno` |
| `ffmpeg` | 音视频合并（高清必需） | `winget install ffmpeg` | `brew install ffmpeg` |

> **提示**：缺少 deno 时 yt-dlp 会报 `No supported JavaScript runtime`；缺少 ffmpeg 时部分平台视频仅有 360p。

### 推荐：配置 yt-dlp 默认值

创建 `~/.config/yt-dlp/config`（Windows: `%APPDATA%/yt-dlp/config.txt`）：

```
--js-runtimes deno
--remote-components ejs:github
-f bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best
```

## 🚀 安装（作为 WorkBuddy Skill）

### 方式一：从 Skill 市场安装（推荐）

在 WorkBuddy 中搜索 `video-downloader` 直接安装。

### 方式二：手动安装

```bash
# 克隆本仓库到 WorkBuddy skills 目录
git clone https://github.com/wudial/video-downloader.git ~/.workbuddy/skills/video-downloader
```

重启 WorkBuddy 后即可使用。

## 📖 使用方法

在 WorkBuddy 对话中直接发送视频链接：

```
下载 https://youtu.be/xxxxxxxx
```

Skill 会自动完成：
1. 环境自检（python / yt-dlp / deno / ffmpeg）
2. 提取视频标题
3. 智能简化文件名（≤10字，繁→简，英→中）
4. 查重并下载最高画质
5. 报告文件位置和详情

## 📁 文件结构

```
video-downloader/
├── SKILL.md              # WorkBuddy Skill 定义文件
├── scripts/
│   └── get_title.py      # 视频标题提取脚本（UTF-8 安全）
├── README.md             # 本文件
├── LICENSE               # MIT 开源协议
└── .gitignore            # Git 忽略规则
```

## ⚠️ 常见问题

### 下载后中文标题乱码

已通过内置 `get_title.py` 中的 `sys.stdout.reconfigure(encoding='utf-8')` 解决。如仍有问题，请确保终端支持 UTF-8。

### 视频没有声音

确保 `ffmpeg` 已安装并在 PATH 中。部分平台（如 Twitter/X）的视频音视频分离，需要 ffmpeg 合并。

### 画质只有 360p

安装 `ffmpeg`。YouTube 高清视频音视频分离，需要 ffmpeg 合并。

### `No supported JavaScript runtime` 警告

安装 `deno` 并在 yt-dlp 配置中加上 `--js-runtimes deno`。

## 📄 License

[MIT License](LICENSE)

## 🙏 致谢

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) — 强大的视频下载工具
- [WorkBuddy](https://www.workbuddy.ai) — AI 助手平台
