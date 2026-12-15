# -*- coding: utf-8 -*-
# ============================================================
# Project: ImageResizer
# Version: 1.0.0
# Author: 羽中
# Copyright (C) 2026 羽中
# License: GNU General Public License v3.0
# SPDX-License-Identifier: GPL-3.0-only
# Repository: https://github.com/Sleepwalker177/ImageResizer
# ============================================================
#
# This program is free software: you can redistribute it
# and/or modify it under the terms of the GNU General
# Public License, version 3, as published by the
# Free Software Foundation.
#
# This program is distributed in the hope that it will
# be useful, but WITHOUT ANY WARRANTY; without even
# the implied warranty of MERCHANTABILITY or FITNESS
# FOR A PARTICULAR PURPOSE.
#
# See the GNU General Public License for more details.
# ============================================================
"""Windows 本地批量图片调整工具。依赖 Pillow；界面使用 Tkinter。"""
APP_NAME = "ImageResizer"
APP_VERSION = "1.0.0"
APP_AUTHOR = "羽中"
APP_COPYRIGHT = "Copyright © 2026 羽中"
APP_WEBSITE = "https://github.com/Sleepwalker177/ImageResizer"

import queue
import threading
import tkinter as tk
import webbrowser
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from PIL import Image, ImageOps

MODES = ("限制最大宽高", "等比缩放并填充", "等比缩放并裁剪", "固定宽度", "固定高度")
EXTENSIONS = {".jpg", ".jpeg", ".jfif", ".png", ".webp", ".bmp", ".tif", ".tiff", ".gif"}
LANCZOS = Image.Resampling.LANCZOS

def resize_image(image, width, height, mode):
    w, h = image.size
    if mode in MODES[:2]:
        scale = min(width / w, height / h)
        size = (max(1, round(w * scale)), max(1, round(h * scale)))
        result = image.resize(size, LANCZOS)
        if mode == MODES[1]:
            alpha = image.mode == "RGBA"
            canvas = Image.new(image.mode, (width, height),
                               (0, 0, 0, 0) if alpha else (255, 255, 255))
            canvas.paste(result, ((width - size[0]) // 2, (height - size[1]) // 2))
            return canvas
        return result
    if mode == MODES[2]:
        return ImageOps.fit(image, (width, height), method=LANCZOS)
    if mode == MODES[3]:
        size = (width, max(1, round(h * width / w)))
    else:
        size = (max(1, round(w * height / h)), height)
    return image.resize(size, LANCZOS)

def process_one(path, output, width, height, mode, quality):
    with Image.open(path) as original:
        if getattr(original, "n_frames", 1) > 1:
            raise ValueError("多帧图片暂不支持，已跳过以保护原始内容")
        fmt = original.format
        if fmt not in {"JPEG", "PNG", "WEBP", "BMP", "TIFF", "GIF"}:
            raise ValueError(f"暂不支持的实际格式：{fmt}")
        icc = original.info.get("icc_profile")
        has_alpha = "A" in original.getbands() or "transparency" in original.info
        image = ImageOps.exif_transpose(original)
        old_size = image.size
        # 示例统一为普通 RGB/RGBA；不保留高位深或特殊颜色模式。
        image = image.convert("RGBA" if has_alpha else "RGB")
        result = resize_image(image, width, height, mode)
        if fmt in {"JPEG", "BMP"} and result.mode == "RGBA":
            background = Image.new("RGB", result.size, "white")
            background.paste(result, mask=result.getchannel("A"))
            result = background
        if fmt == "GIF":
            result = result.convert("RGBA" if has_alpha else "RGB")
        options = {}
        if fmt in {"JPEG", "WEBP"}:
            options["quality"] = quality
        if fmt == "PNG":
            options["compress_level"] = 6
        # 仅在色彩空间未从特殊模式转换时沿用 ICC。
        if icc and original.mode in {"RGB", "RGBA"} and fmt in {"JPEG", "PNG", "WEBP", "TIFF"}:
            options["icc_profile"] = icc
        ext = {"JPEG": ".jpg", "PNG": ".png", "WEBP": ".webp",
               "BMP": ".bmp", "TIFF": ".tiff", "GIF": ".gif"}[fmt]
        stem = path.stem + f"_{result.width}x{result.height}"
        # 独占创建，不覆盖既有文件；写入失败时清理不完整文件。
        n = 0
        while True:
            dest = output / (stem + (f"_{n}" if n else "") + ext)
            try:
                handle = dest.open("xb")
                break
            except FileExistsError:
                n += 1
        try:
            with handle:
                result.save(handle, format=fmt, **options)
        except Exception:
            dest.unlink(missing_ok=True)
            raise
        return f"{path.name}: {old_size[0]}×{old_size[1]} → {result.width}×{result.height} | {dest.name}"

class App:
    def __init__(self, root):
        self.root = root
        root.title(f"{APP_NAME} v{APP_VERSION} - 批量图片像素调整")
        menubar = tk.Menu(root)
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(
            label="关于 ImageResizer",
            command=self.show_about
        )
        help_menu.add_command(
            label="GitHub 项目主页",
            command=lambda: webbrowser.open(APP_WEBSITE)
        )
        help_menu.add_separator()
        help_menu.add_command(
            label="退出",
            command=self.close
        )
        menubar.add_cascade(
            label="帮助",
            menu=help_menu
        )
        root.config(menu=menubar)
        root.geometry("760x600")
        root.minsize(640, 500)
        self.files = []
        self.events = queue.Queue()
        self.running = False
        self.out = tk.StringVar()
        self.width = tk.StringVar(value="640")
        self.height = tk.StringVar(value="1080")
        self.mode = tk.StringVar(value=MODES[3])
        self.quality = tk.StringVar(value="95")
        self.count = tk.StringVar(value="尚未选择图片")
        self.status = tk.StringVar(value="就绪")
        body = ttk.Frame(root, padding=18)
        body.pack(fill="both", expand=True)
        ttk.Label(body, text="批量图片像素调整", font=("Microsoft YaHei UI", 17, "bold")).pack(anchor="w")
        ttk.Label(body, text="等比缩放 · 本地处理 · 不覆盖原图").pack(anchor="w", pady=(0, 15))
        row = ttk.Frame(body); row.pack(fill="x", pady=5)
        self.add = ttk.Button(row, text="选择多张图片", command=self.pick_files)
        self.add.pack(side="left")
        self.folder = ttk.Button(row, text="选择图片文件夹", command=self.pick_folder)
        self.folder.pack(side="left", padx=6)
        ttk.Label(row, textvariable=self.count).pack(side="left", padx=8)
        row = ttk.Frame(body); row.pack(fill="x", pady=5)
        ttk.Label(row, text="输出目录").pack(side="left")
        self.out_entry = ttk.Entry(row, textvariable=self.out)
        self.out_entry.pack(side="left", fill="x", expand=True, padx=8)
        self.out_button = ttk.Button(row, text="浏览", command=self.pick_output)
        self.out_button.pack(side="left")
        row = ttk.Frame(body); row.pack(fill="x", pady=5)
        ttk.Label(row, text="目标宽度 px").pack(side="left")
        self.w_entry = ttk.Entry(row, textvariable=self.width, width=10); self.w_entry.pack(side="left", padx=6)
        ttk.Label(row, text="目标高度 px").pack(side="left", padx=(12,0))
        self.h_entry = ttk.Entry(row, textvariable=self.height, width=10); self.h_entry.pack(side="left", padx=6)
        ttk.Label(row, text="JPEG/WebP 质量").pack(side="left", padx=(12,0))
        self.q_entry = ttk.Entry(row, textvariable=self.quality, width=5); self.q_entry.pack(side="left", padx=6)
        row = ttk.Frame(body); row.pack(fill="x", pady=5)
        ttk.Label(row, text="调整模式").pack(side="left")
        self.combo = ttk.Combobox(row, textvariable=self.mode, values=MODES, state="readonly", width=23)
        self.combo.pack(side="left", padx=8)
        self.combo.bind("<<ComboboxSelected>>", self.update_mode)
        ttk.Label(body, text="填充：透明图使用透明背景，其他图片使用白色；裁剪：居中裁剪。").pack(anchor="w", pady=4)
        self.start = ttk.Button(body, text="开始批量处理", command=self.run)
        self.start.pack(fill="x", pady=10)
        self.progress = ttk.Progressbar(body, mode="determinate")
        self.progress.pack(fill="x")
        ttk.Label(body, textvariable=self.status).pack(anchor="w", pady=5)
        log_frame = ttk.Frame(body); log_frame.pack(fill="both", expand=True)
        self.log = tk.Text(log_frame, wrap="word", height=10, state="disabled", font=("Consolas", 10))
        scroll = ttk.Scrollbar(log_frame, command=self.log.yview)
        self.log.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y"); self.log.pack(side="left", fill="both", expand=True)
        self.update_mode()
        root.after(100, self.poll)
        root.protocol("WM_DELETE_WINDOW", self.close)

    def update_mode(self, event=None):
        self.w_entry.configure(state="disabled" if self.mode.get() == MODES[4] else "normal")
        self.h_entry.configure(state="disabled" if self.mode.get() == MODES[3] else "normal")

    def set_files(self, paths):
        self.files = list(dict.fromkeys(Path(p) for p in paths))
        self.count.set(f"已选择 {len(self.files)} 张")
        if self.files and not self.out.get():
            self.out.set(str(self.files[0].parent / "resized"))

    def pick_files(self):
        paths = filedialog.askopenfilenames(filetypes=[
            ("常见图片", "*.jpg *.jpeg *.jfif *.png *.webp *.bmp *.tif *.tiff *.gif"),
            ("所有文件", "*.*")])
        if paths:
            self.set_files(paths)

    def pick_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            try:
                self.set_files(sorted(p for p in Path(folder).iterdir()
                                      if p.is_file() and p.suffix.lower() in EXTENSIONS))
            except OSError as exc:
                messagebox.showerror("读取失败", str(exc))

    def pick_output(self):
        folder = filedialog.askdirectory()
        if folder:
            self.out.set(folder)

    def append(self, line):
        self.log.configure(state="normal")
        self.log.insert("end", line + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def lock(self, locked):
        for widget in (self.add, self.folder, self.out_button, self.out_entry,
                       self.w_entry, self.h_entry, self.q_entry, self.start):
            widget.configure(state="disabled" if locked else "normal")
        self.combo.configure(state="disabled" if locked else "readonly")
        if not locked:
            self.update_mode()

    def run(self):
        mode = self.mode.get()
        try:
            if not self.files or not self.out.get().strip():
                raise ValueError("请选择图片和输出目录")
            w = 1 if mode == MODES[4] else int(self.width.get())
            h = 1 if mode == MODES[3] else int(self.height.get())
            q = int(self.quality.get())
            if min(w, h) <= 0 or not 1 <= q <= 100:
                raise ValueError("宽高必须为正整数，质量范围为 1–100")
            output = Path(self.out.get()).expanduser()
            output.mkdir(parents=True, exist_ok=True)
        except (ValueError, OSError) as exc:
            messagebox.showerror("参数错误", str(exc))
            return
        self.running = True
        self.lock(True)
        self.progress.configure(maximum=len(self.files), value=0)
        self.status.set("处理中……")
        self.append("—— 开始新任务 ——")
        threading.Thread(target=self.worker, args=(tuple(self.files), output, w, h, mode, q),
                         daemon=True).start()
        
    def show_about(self):
        messagebox.showinfo(
            f"关于 {APP_NAME}",
            f"{APP_NAME} v{APP_VERSION}\n\n"
            f"轻量级本地批量图片调整工具\n\n"
            f"开发者：{APP_AUTHOR}\n"
            f"{APP_COPYRIGHT}\n\n"
            f"技术架构：\n"
            f"Python + Pillow + Tkinter\n\n"
            f"开源许可证：GNU GPL v3.0\n"
            f"License: GPL-3.0-only\n\n"
            f"项目主页：\n{APP_WEBSITE}",
            parent=self.root
        )
        
    def worker(self, files, output, w, h, mode, q):
        ok = 0
        for i, path in enumerate(files, 1):
            try:
                msg = process_one(path, output, w, h, mode, q)
                ok += 1
            except Exception as exc:
                msg = f"失败/跳过 {path.name}: {exc}"
            self.events.put(("progress", i, msg))
        self.events.put(("done", ok, len(files)))

    def poll(self):
        try:
            while True:
                kind, a, b = self.events.get_nowait()
                if kind == "progress":
                    self.progress.configure(value=a)
                    self.status.set(f"已处理 {a}/{len(self.files)}")
                    self.append(b)
                else:
                    self.running = False
                    self.lock(False)
                    self.status.set(f"完成：成功 {a} 张，失败或跳过 {b-a} 张")
                    self.append(self.status.get())
        except queue.Empty:
            pass
        self.root.after(100, self.poll)

    def close(self):
        if self.running:
            messagebox.showinfo("正在处理", "请在当前批处理完成后关闭。")
        else:
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
