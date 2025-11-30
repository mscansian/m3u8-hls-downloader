# HLS Downloader
A simple command-line tool to download HLS (m3u8) video streams. It uses ffmpeg to fetch and save video content from m3u8 URLs, with options to download previews or reencode videos for better compatibility.

## Getting Started

Install the package:

```bash
pip install -e .
```

Ensure `ffmpeg` is installed on your system. The tool uses it to download and process videos.

## Usage

Download a video:

```bash
hls-download <m3u8_url> [output_name]
```

Download a preview (e.g., first 30 seconds):

```bash
hls-download <m3u8_url> --preview 30s
```

Reencode to H.264 for better compatibility:

```bash
hls-download <m3u8_url> --reencode
```

## Disclaimer
This tool is for personal use only. Do not use it to download copyrighted material without proper authorization.