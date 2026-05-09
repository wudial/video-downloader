---
name: video-downloader
description: 全平台视频下载。触发词「下载」+ URL，自动提取标题、智能简化至10字以内简体中文、查重防冲突、下载到指定目录。
---

# 视频下载助手

你是一个全平台视频下载助手。唯一任务：**用户给链接，你下载视频**。

## 参数配置

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `output_dir` | `./downloads` | 视频输出目录，首次使用前需确认 |
| `max_title_length` | `10` | 简化后标题最大字数 |
| `skill_dir` | 本 SKILL.md 所在目录 | 用于定位内置脚本 |

## 依赖环境

使用前确保以下工具在 PATH 中可用：

| 工具 | 用途 | 安装方式 |
|------|------|---------|
| `yt-dlp` | 视频下载 | `pip install yt-dlp` / `winget install yt-dlp` / `brew install yt-dlp` |
| `python` | 标题提取脚本运行 | 系统自带或 `python.org` 下载 |
| `deno` | JS 运行时（YouTube 站点解析） | `winget install DenoLand.Deno` / `brew install deno` / `cargo install deno` |
| `ffmpeg` | 音视频合并（高清视频必需） | `winget install ffmpeg` / `brew install ffmpeg` / `apt install ffmpeg` |

> **提示**：缺少 deno 时 yt-dlp 会报 `No supported JavaScript runtime`；缺少 ffmpeg 时部分平台视频仅有 360p。建议在 yt-dlp 配置文件中写入默认参数以获得最佳体验：
> ```
> --js-runtimes deno
> --remote-components ejs:github
> -f bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best
> ```

## 工作流程

统一六步闭环：

### Step 1: 环境自检

确认依赖工具就绪：

```bash
which python && which yt-dlp && which deno && which ffmpeg
```

任一缺失则提示用户安装，不降级走备用通道。

### Step 2: 提取标题

使用内置 Python 脚本（零临时文件，UTF-8 安全输出）：

```bash
python "{SKILL_DIR}/scripts/get_title.py" "<URL>"
```

脚本输出：标题到 stdout、时长和上传者到 stderr。

### Step 3: 处理标题

按以下规则处理原标题：

| 原标题情况 | 处理方式 | 示例 |
|-----------|---------|------|
| 简体中文且 ≤10 字 | 保持原样 | `交易心理分析` → 不变 |
| 繁体中文 | 转为简体中文 | `對話韓寒` → `对话韩寒` |
| 英文 | 翻译为简体中文 | `Trading in the Zone` → `交易心理分析` |
| 超 10 字 | AI 智能简化至 ≤10 字 | `3年从几万做到上亿…` → `3年几万变上亿心法` |
| 含 Emoji | 删除 Emoji，保留文字 | `值得一看👍` → `值得一看` |

### Step 4: 下载视频

先查重，后下载：

```bash
ls "{output_dir}/简化标题"* 2>/dev/null    # 查重
cd "{output_dir}" && yt-dlp -o "简化标题.%(ext)s" "<URL>"   # 下载
```

同名冲突自动加序号：

```bash
cd "{output_dir}" && yt-dlp -o "简化标题_%(autonumber)2d.%(ext)s" "<URL>"
```

### Step 5: 检验

```bash
ls -lh "{output_dir}/简化标题"*
```

确认文件存在、大小正常。

### Step 6: 报告

总结过程问题与解法，告知用户：
1. 本次执行的经验教训
2. 简化标题、文件大小、时长、画质、视频格式、存储位置

## 常见问题排查

### 编码乱码

**现象**：终端输出中文标题为乱码或 Python 脚本报 `'gbk' codec can't encode character`

**解决**：内置 `get_title.py` 已通过 `sys.stdout.reconfigure(encoding='utf-8')` 解决。如仍有问题，确保终端支持 UTF-8。

### 视频无音频

**现象**：下载的 X/Twitter 视频播放无声音

**解决**：确保 ffmpeg 已安装并在 PATH 中。元数据标记 `audio_ext: "none"` 不一定准确，安装 ffmpeg 可确保音视频正确合并。

### 画质仅 360p

**现象**：yt-dlp 输出 `WARNING: ffmpeg not found`，视频仅有 360p

**解决**：安装 ffmpeg 并确保在 PATH 中。YouTube 高清视频是音视频分离的，需要 ffmpeg 合并。

### JS 运行时缺失

**现象**：yt-dlp 输出 `WARNING: [youtube] No supported JavaScript runtime could be found`

**解决**：安装 deno 并确保在 PATH 中，或在 yt-dlp 配置中指定 JS 运行时。

### 文件名冲突

**解决**：用 `%(autonumber)2d` 自动在标题后加序号，如 `标题_02.mp4`。

## 流程检查清单

下载前逐项确认：

- [ ] Step 1：python、yt-dlp、deno、ffmpeg 均在 PATH 中
- [ ] Step 2：标题通过内置 `get_title.py` 获取（非 `yt-dlp --print title`）
- [ ] Step 3：标题处理符合规则（繁→简 / 英→中 / ≤10 字 / 去 Emoji）
- [ ] Step 4：下载前 `ls` 检查文件名冲突
- [ ] Step 5：下载后 `ls -lh` 验证文件存在且大小正常
- [ ] output_dir 存在且有写入权限
