#!/usr/bin/env python3
"""Get video title via yt-dlp JSON, safe for Chinese/Unicode output."""
import subprocess
import json
import sys

def get_info(url):
    result = subprocess.run(
        ["yt-dlp", "-j", "--no-playlist", url],
        capture_output=True, text=True, check=True
    )
    return json.loads(result.stdout)

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    if len(sys.argv) < 2:
        print("Usage: python get_title.py <URL>", file=sys.stderr)
        sys.exit(1)

    try:
        info = get_info(sys.argv[1])
        print(info.get("title", ""))
        duration = info.get("duration", 0)
        if duration:
            print(f"DURATION: {int(duration)//60}:{int(duration)%60:02d}", file=sys.stderr)
        uploader = info.get("uploader", "")
        if uploader:
            print(f"UPLOADER: {uploader}", file=sys.stderr)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
