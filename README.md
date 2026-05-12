

# SONY ICD-PX470 录音标记自动切割工具 
基于索尼ICD-PX470录音笔的标记文件（.tmk），自动切割音频文件并导出无损WAV片段，开箱即用、无需复杂配置。
![Python Version](https://img.shields.io/badge/python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![FFmpeg](https://img.shields.io/badge/FFmpeg-内置-orange) 

##  核心功能 
- 解析索尼ICD-PX470原生 `.tmk` 标记文件，自动提取时间戳 
- 生成连续切割区间（0s → 首个标记 → 下一个标记 → 结尾）
- 支持 MP3/WAV/M4A/FLAC 等主流音频格式
- 打包版 EXE 内包含的是 LGPL 版本的 FFmpeg 动态链接库，对应的源代码可从 FFmpeg 官网获取
---
##  方式一：使用已打包的 EXE
1. 下载 `cut_audio.exe` 
2. 与**标记文件**、**音频文件**放在同一文件夹 
3. 执行命令： 
	cut_audio.exe 标记文件.tmk 音频文件.mp3
## 方式二：从源码运行
需要安装 Python 3.1+ 和 FFmpeg。
---
	git clone https://github.com/rlightcn-web/cut_audio.git
	cd cut_audio
	python -m venv .venv
	.venv\Scripts\activate          # Windows
	# source .venv/bin/activate     # macOS/Linux
	pip install -r requirements.txt
	python cut_audio.py 标记文件.tmk 录音文件.mp3
---
## 示例

假设 `my_recording.tmk` 内容如下：
---
	[00000:03.00]
	[00000:19.00]
	[00001:33.00]

执行：
---

	cut_audio.exe my_recording.tmk my_recording.mp3

---

输出目录 `my_recording_切割/` 下会生成：

- `片段_001.wav` → 0.0s – 3.0s
    
- `片段_002.wav` → 3.0s – 19.0s
    
- `片段_003.wav` → 19.0s – 93.0s
    
同时会在音频文件同级目录下创建 `音频文件名_切割/` 文件夹，所有片段按顺序保存为 WAV 格式。
> **注意**：程序会自动跳过长度为 0 的区间（比如相邻两个标记时间相同），并从 0 秒开始切割到第一个标记点。

## 📜 许可证
本项目采用 MIT 许可证。
注意：本程序使用的 FFmpeg 是独立第三方软件，遵循 LGPL/GPL 许可证。打包时如果内置了 GPL 版本的 FFmpeg，需遵守其开源要求（本程序仅提供获取方式，不直接分发 FFmpeg 源码，用户可自行选择下载符合自己需求的版本）。
