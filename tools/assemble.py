#!/usr/bin/env python3
"""把 app/parts/main.py.part* 还原成 app/main.py，并从 assets/icon.b64 还原 app/icon.png。

用法（仓库根目录）：
    python tools/assemble.py
"""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    parts = sorted((ROOT / 'app' / 'parts').glob('main.py.part*'))
    if not parts:
        raise SystemExit('未找到 app/parts/main.py.part*')
    text = ''.join(p.read_text(encoding='utf-8') for p in parts)
    out = ROOT / 'app' / 'main.py'
    out.write_text(text, encoding='utf-8')
    print(f'app/main.py  {out.stat().st_size} bytes ({len(parts)} parts)')
    icon_b64 = ROOT / 'assets' / 'icon.b64'
    if icon_b64.is_file():
        icon = ROOT / 'app' / 'icon.png'
        icon.write_bytes(base64.b64decode(icon_b64.read_text(encoding='ascii')))
        print(f'app/icon.png {icon.stat().st_size} bytes')

if __name__ == '__main__':
    main()
