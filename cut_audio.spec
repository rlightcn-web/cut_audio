# -*- mode: python ; coding: utf-8 -*-
import os

# 自动获取当前文件夹下的 ffmpeg.exe
ffmpeg_path = os.path.join(os.getcwd(), "ffmpeg.exe")

a = Analysis(
    ['cut_audio.py'],
    pathex=[],
    binaries=[
        (ffmpeg_path, 'ffmpeg_bin')  # 动态 ffmpeg 路径
    ],
    datas=[],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='cut_audio',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,      # 保留控制台窗口用于查看调试信息
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)