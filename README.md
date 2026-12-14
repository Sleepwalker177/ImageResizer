# ImageResizer

一款基于 Python、Pillow 和 Tkinter 开发的 Windows 本地批量图片像素调整工具。

A lightweight, offline batch image resizing application for Windows.

## Features | 功能特性

* 批量选择图片或图片文件夹
* 默认固定宽度 640 px，自动等比例调整高度
* 支持五种图片尺寸调整模式
* 支持 JPG、JPEG、PNG、WebP、BMP、TIFF、静态 GIF
* Lanczos 高质量图像重采样
* 自定义 JPEG / WebP 输出质量
* 自动校正 EXIF 图片旋转方向
* 支持常规透明图片
* 实时处理进度与错误日志
* 完全离线运行，不上传图片
* 自动保护原始图片，避免覆盖

## Resize Modes | 缩放模式

| Mode         | Description    |
| ------------ | -------------- |
| Fit          | 限制最大宽高         |
| Pad          | 等比缩放并填充        |
| Crop         | 等比缩放并裁剪        |
| Fixed Width  | 固定宽度，默认 640 px |
| Fixed Height | 固定高度           |

## Technology Stack | 技术栈

* Python 3.13
* Pillow
* Tkinter / ttk
* PyInstaller
* Windows 11

## Installation | 安装

在 GitHub Releases 页面下载 Windows 可执行文件（发布后可用），双击运行。

## Development | 本地开发

创建 Python 虚拟环境：

```powershell
python -m venv .venv
```

激活虚拟环境：

```powershell
.\.venv\Scripts\Activate.ps1
```

安装依赖：

```powershell
python -m pip install -r requirements.txt
```

运行程序：

```powershell
python image_resizer.py
```

## Build | 软件打包

```powershell
python -m PyInstaller --noconfirm --clean --onefile --windowed --name ImageResizer image_resizer.py
```

打包完成后，可执行文件位于：

```text
dist/ImageResizer.exe
```

## Roadmap | 开发计划

* [x] 基础图形界面
* [x] 批量图片缩放
* [x] 固定宽度 640 px
* [x] 多种图片处理模式
* [ ] 文件拖拽支持
* [ ] 高 DPI 界面适配
* [ ] 自动保存用户设置
* [ ] 禁止放大小尺寸图片
* [ ] HEIC / AVIF 格式支持
* [ ] 图片实时预览
* [ ] PySide6 现代化图形界面
* [ ] GitHub Actions 自动化构建

## Privacy | 隐私

所有图片均在本地计算机处理，程序不需要网络连接，不会上传用户图片。

## Limitations | 当前限制

暂不支持动态图片和多页图片的完整处理。缩放过程中可能无法完整保留 EXIF、高位深和特殊色彩模式。

## Version | 版本

V1.0.0 — Initial Version
