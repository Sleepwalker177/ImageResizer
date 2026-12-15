# ImageResizer

[![Release](https://img.shields.io/github/v/release/Sleepwalker177/ImageResizer?style=flat-square&logo=github&label=Release)](https://github.com/Sleepwalker177/ImageResizer/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/Sleepwalker177/ImageResizer/total?style=flat-square&label=Downloads)](https://github.com/Sleepwalker177/ImageResizer/releases)
[![License: GPL-3.0](https://img.shields.io/badge/License-GPLv3-blue?style=flat-square)](LICENSE)
![Windows 11](https://img.shields.io/badge/Platform-Windows%2011-0078D4?style=flat-square)
![Python 3.13](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)

**A lightweight, offline batch image resizing application for Windows.**

一款基于 Python、Pillow 和 Tkinter 开发的 Windows 本地批量图片像素调整工具。默认固定宽度 **640 px**，自动等比例计算高度（整数像素舍入除外）。

[![Download for Windows](https://img.shields.io/badge/Download%20for%20Windows-EXE-0078D4?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Sleepwalker177/ImageResizer/releases/latest/download/ImageResizer.exe)

[最新版 / Latest Release](https://github.com/Sleepwalker177/ImageResizer/releases/latest) · [历史版本 / Releases](https://github.com/Sleepwalker177/ImageResizer/releases) · [问题反馈 / Issues](https://github.com/Sleepwalker177/ImageResizer/issues)

## Features | 功能特性

- 批量选择多张图片或整个文件夹（不递归子目录）。
- 默认固定宽度 640 px，自动等比例调整高度。
- 支持五种图片缩放模式。
- 支持 JPG、JPEG、JFIF、PNG、WebP、BMP、单页 TIFF、静态 GIF。
- Lanczos 高质量图像重采样。
- 自定义 JPEG / WebP 输出质量，默认 95。
- 自动校正 EXIF 图片旋转方向。
- 支持常规透明图片（输出格式须支持透明度）。
- 默认输出至首张图片所在目录下的 `resized` 文件夹，也可手动指定。
- 输出文件名包含实际像素尺寸，同名时自动追加编号，不覆盖原图或已有输出文件。
- 后台批量处理、实时进度与错误日志。
- 内置开发者信息、版权声明与关于窗口。
- 图片处理完全离线，不上传图片。

## Resize Modes | 缩放模式

| Mode | 模式 | Description |
| --- | --- | --- |
| Fixed Width | 固定宽度（默认） | 指定宽度，高度自动计算 |
| Fixed Height | 固定高度 | 指定高度，宽度自动计算 |
| Fit | 限制最大宽高 | 在指定边界内等比缩放，不裁剪、不填充 |
| Pad | 等比缩放并填充 | 输出指定宽高，白色或透明背景填充 |
| Crop | 等比缩放并裁剪 | 输出指定宽高，居中裁剪 |

默认宽度 640 px 时：

| Original size (px) | Output size (px) |
| ---: | ---: |
| 4000 × 3000 | 640 × 480 |
| 1920 × 1080 | 640 × 360 |
| 1080 × 1920 | 640 × 1138 |
| 2048 × 2048 | 640 × 640 |

## Download | 下载与安装

1. 打开 [GitHub Releases](https://github.com/Sleepwalker177/ImageResizer/releases/latest)。
2. 从 Assets 下载 [`ImageResizer.exe`](https://github.com/Sleepwalker177/ImageResizer/releases/latest/download/ImageResizer.exe)。
3. 双击运行，无需额外安装 Python 或 Pillow。

首个正式版本为 v1.0.0。可通过页面顶部的下载按钮获取最新版本的 EXE，也可在 Release 页面查看发布说明及其他附件。

### System requirements | 系统要求

- Windows 11（其他 Windows 版本尚未验证）。
- 与发布的 EXE 兼容的处理器架构。

### Verify download | 文件完整性校验

若 Release 提供 `SHA256SUMS.txt`，在下载目录打开 PowerShell：

```powershell
$actual = (Get-FileHash .\ImageResizer.exe -Algorithm SHA256).Hash
$expected = ((Get-Content .\SHA256SUMS.txt -TotalCount 1).Trim() -split '\s+')[0]
$actual -eq $expected
```

返回 `True` 表示文件哈希与公布值一致。SHA256 校验不是数字签名，不能独立证明发布者身份。

当前 EXE 未进行 Authenticode 数字代码签名，可能触发 Windows SmartScreen 提示。请通过本项目官方 Release 获取软件，不要关闭系统安全防护。

## Usage | 使用方法

1. 点击“选择多张图片”或“选择图片文件夹”。
2. 选择调整模式及目标像素尺寸。
3. 设置输出目录及 JPEG / WebP 质量。
4. 点击“开始批量处理”，查看处理进度及日志。
5. 在输出目录检查处理结果。

## Technology Stack | 技术栈

| Component | Version / Role |
| --- | --- |
| Python | 3.13.7 |
| Pillow | 13.0.0 — Image processing |
| Tkinter / ttk | GUI |
| PyInstaller | 6.22.3 — Windows EXE packaging |
| Git / GitHub | Version control and releases |
| VS Code | Development |

上述版本为 v1.0.0 的开发环境记录。

## Development | 本地开发

在 Windows PowerShell 中执行：

```powershell
git clone https://github.com/Sleepwalker177/ImageResizer.git
cd ImageResizer
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe image_resizer.py
```

直接调用虚拟环境中的解释器，无需修改 PowerShell 执行策略。在 VS Code 中可通过 `Python: Select Interpreter` 选择 `.venv\Scripts\python.exe`。

## Build | 软件打包

在 Windows 项目根目录执行：

```powershell
.\.venv\Scripts\python.exe -m PyInstaller --noconfirm --clean --onefile --windowed --name ImageResizer --version-file version_info.txt image_resizer.py
```

若项目包含 `build.bat`，也可执行：

```powershell
.\build.bat
```

打包完成后，可执行文件位于 `dist/ImageResizer.exe`。

生成 SHA256 校验文件（若打包脚本已生成，可跳过）：

```powershell
$hash = (Get-FileHash .\dist\ImageResizer.exe -Algorithm SHA256).Hash.ToLower()
"$hash  ImageResizer.exe" | Set-Content -Encoding ascii .\dist\SHA256SUMS.txt
```

正式发布时应确保 EXE、校验文件及 Git Tag 对应同一源码版本。

## Project Structure | 项目结构

```text
ImageResizer/
├── image_resizer.py       # 主程序
├── version_info.txt       # Windows 版本资源
├── requirements.txt       # Python 依赖
├── build.bat              # 打包脚本（如已创建）
├── README.md              # 项目说明
├── LICENSE                # GNU GPL v3
└── .gitignore             # Git 忽略规则
```

`.venv/`、`build/`、`dist/` 等本地生成目录不提交到 Git 仓库。

## Known Limitations | 已知限制

- 动态 GIF、动画 WebP 等多帧图片及多页 TIFF 暂不支持完整处理。
- 固定宽度模式默认允许放大小尺寸图片。
- 目标尺寸与原图宽高比不一致时，需要选择适应边界、填充或裁剪。
- JPEG 重新编码可能产生质量损失，等比缩放不等于无损处理。
- 暂不完整保留 EXIF、高位深和特殊色彩模式。
- 暂不支持 HEIC、AVIF、RAW、SVG 等扩展格式。
- 当前采用传统 Tkinter 界面，暂不支持拖拽及缩略图预览。

## Roadmap | 开发计划

### v1.0.0 — Initial Release

- [x] 基础图形界面
- [x] 批量图片缩放
- [x] 固定宽度 640 px
- [x] 五种图片处理模式
- [x] 开发者信息、版权声明及关于窗口
- [ ] 最终 EXE 测试及 GitHub Release 发布

### v1.1.0 — Fluent UI Redesign (Planned)

- [ ] 使用 PySide6 重构图形界面
- [ ] Windows 11 Fluent Design 设计语言及 Mica 云母材质
- [ ] 浅色与深色主题、高 DPI 适配
- [ ] 现代化卡片式布局、专属图标
- [ ] 优化处理进度和日志显示

### Future improvements | 后续规划

- [ ] 文件及文件夹拖拽
- [ ] 自动保存用户设置、快捷尺寸预设
- [ ] 禁止放大小尺寸图片
- [ ] HEIC / AVIF 格式支持
- [ ] 文件列表、缩略图及处理前后对比
- [ ] 可选保留 EXIF 元数据
- [ ] GitHub Actions 自动化构建与发布

以上为开发计划，实际功能以发布版本为准。

## Privacy | 隐私

All image processing is performed locally. The application does not upload images or require an online service for resizing.

所有图片缩放操作均在本地完成，不需要网络服务，不会上传用户图片。主动打开 GitHub 项目主页时将使用浏览器访问相关网站。

## Contributing | 贡献与反馈

欢迎通过 [GitHub Issues](https://github.com/Sleepwalker177/ImageResizer/issues) 提交问题及功能建议，或通过 Pull Request 贡献代码。

提交贡献时，请确认你有权提供相关代码，并同意按本项目的 GPL-3.0-only 许可证授权贡献内容。

## Author | 开发者

- **Developer:** Sleepwalker177
- **GitHub:** [@Sleepwalker177](https://github.com/Sleepwalker177)
- **Copyright:** Copyright © 2026 Sleepwalker177

## License | 开源许可证

The original ImageResizer project code is licensed under the **GNU General Public License, version 3 only (GPL-3.0-only)**. See [LICENSE](LICENSE) for the full license text.

本项目原创代码采用 GNU 通用公共许可证第 3 版（GPL-3.0-only）授权。允许使用、研究、修改及分发软件（包括商业用途）；在分发 GPL 所覆盖的软件或衍生作品时，须遵守 GPLv3 的相关许可、版权声明和对应源代码提供义务。仅私人使用或修改不要求公开源代码。

本软件按许可证规定不提供担保。第三方组件保留各自的许可证及版权声明。

分发 EXE 时，应提供适用的许可与版权声明，并按 GPLv3 第 6 条等规定提供完整的对应源代码及相关构建材料。本仓库的版本标签与构建脚本用于帮助定位相应源码。

---

**ImageResizer · v1.0.0**
