#!/usr/bin/env python3
"""解压 app/main.py 中的部署包，得到可查看/修改的 Python 源码（压缩版）。

用法（仓库根目录，先运行 tools/assemble.py）：
    python tools/unpack.py
输出：
    build/study_cam_min.py
"""
import base64
import re
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    text = (ROOT / 'app' / 'main.py').read_text(encoding='utf-8')
    chunks = re.findall(r"_S\s*\+=\s*'([^']*)'", text)
    if not chunks:
        raise SystemExit('未在 app/main.py 中找到压缩数据')
    raw = base64.b64decode(''.join(chunks))
    code = zlib.decompress(raw).decode('utf-8')
    out = ROOT / 'build' / 'study_cam_min.py'
    out.parent.mkdir(exist_ok=True)
    out.write_text(code, encoding='utf-8')
    print('已解压 ->', out, len(code.encode('utf-8')), 'bytes')

if __name__ == '__main__':
    main()
