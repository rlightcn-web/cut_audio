#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
import re
from pydub import AudioSegment

# ---------- 辅助函数 ----------
def get_resource_path(relative_path):
    """获取 PyInstaller 打包后内部资源的绝对路径"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def parse_timestamps(marker_file):
    """
    从标记文件中提取所有时间戳（秒数，浮点）
    支持格式：[分:秒] 或 [分:秒.毫秒]，分和秒可以是任意整数，秒可以带小数
    """
    timestamps = []
    with open(marker_file, 'rb') as f:
        data = f.read()
    # 匹配字节形式的 [数字:数字(可带小数点)]
    pattern = rb'\[(\d+):([\d.]+)\]'
    for match in re.finditer(pattern, data):
        minutes = int(match.group(1))
        seconds = float(match.group(2))
        total_sec = minutes * 60 + seconds
        timestamps.append(total_sec)
    if not timestamps:
        raise ValueError("标记文件中未找到有效的时间戳")
    return timestamps

def build_cut_intervals(timestamps):
    """
    根据时间戳构建切割区间列表。
    规则：从0开始，每个相邻点构成一个区间，跳过长度为0的区间。
    返回 [(start, end), ...]
    """
    intervals = []
    # 从0到第一个时间戳
    if timestamps[0] > 0:
        intervals.append((0.0, timestamps[0]))
    # 相邻时间戳之间的区间
    for i in range(len(timestamps) - 1):
        start = timestamps[i]
        end = timestamps[i+1]
        if end > start:   # 跳过长度为0的区间
            intervals.append((start, end))
    if not intervals:
        raise ValueError("没有有效的切割区间（时间戳可能全部相等或只有一个）")
    return intervals

def cut_audio(audio_path, intervals, output_dir):
    # 先设置 ffmpeg（必须放在加载音频之前）
    ffmpeg_path = get_resource_path(os.path.join("ffmpeg_bin", "ffmpeg.exe"))
    if os.path.exists(ffmpeg_path):
        AudioSegment.converter = ffmpeg_path
        print(f"已指定 ffmpeg 路径: {ffmpeg_path}")
    else:
        print("警告: 未找到打包的 ffmpeg，将尝试使用系统 PATH 中的 ffmpeg。")

    # 加载音频
    print(f"正在加载音频: {audio_path}")
    audio = AudioSegment.from_file(audio_path)
    total_duration = len(audio) / 1000.0

    os.makedirs(output_dir, exist_ok=True)
    for idx, (start, end) in enumerate(intervals, start=1):
        if end > total_duration:
            print(f"警告: 区间 [{start}, {end}] 超出音频长度，截断至末尾")
            end = total_duration
        if start >= total_duration:
            print(f"跳过超出范围的起始点 {start}")
            continue
        start_ms = int(start * 1000)
        end_ms = int(end * 1000)
        segment = audio[start_ms:end_ms]
        out_path = os.path.join(output_dir, f"片段_{idx:03d}.wav")
        print(f"导出: {out_path} ({start:.2f}s - {end:.2f}s)")
        segment.export(out_path, format="wav")
    print(f"切割完成！共 {len(intervals)} 个文件，保存在: {output_dir}")

def main():
    if len(sys.argv) != 3:
        print("用法: cut_audio.exe 标记文件.txt 音频文件.mp3")
        sys.exit(1)
    marker_file = sys.argv[1]
    audio_file = sys.argv[2]
    # 检查文件存在
    if not os.path.isfile(marker_file):
        print(f"错误: 标记文件不存在 -> {marker_file}")
        sys.exit(1)
    if not os.path.isfile(audio_file):
        print(f"错误: 音频文件不存在 -> {audio_file}")
        sys.exit(1)

    timestamps = parse_timestamps(marker_file)
    print(f"解析到时间戳: {[round(t,2) for t in timestamps]}")
    intervals = build_cut_intervals(timestamps)
    print(f"切割区间: {[(round(s,2), round(e,2)) for s,e in intervals]}")

    base_name = os.path.splitext(os.path.basename(audio_file))[0]
    output_dir = os.path.join(os.path.dirname(audio_file), f"{base_name}_切割")
    cut_audio(audio_file, intervals, output_dir)

if __name__ == "__main__":
    main()