import json
import os
import re


def ok(p):
    return os.path.exists(p) and os.path.getsize(p) > 5000


icons = []
if ok("icon192.png"):
    icons.append({"src": "./icon192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"})
if ok("icon512.png"):
    icons.append({"src": "./icon512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"})
icons.append({"src": "./icon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any"})

man = {
    "name": "行政组织理论70分通关",
    "short_name": "行政70分",
    "description": "00319 行政组织理论（2019 版）自考 70 分通关手册",
    "start_url": "./",
    "scope": "./",
    "display": "standalone",
    "orientation": "portrait",
    "background_color": "#f7f1e3",
    "theme_color": "#9b3a2e",
    "lang": "zh-CN",
    "icons": icons,
}

body = json.dumps(man, ensure_ascii=False, indent=1)
for name in ("manifest.json", "manifest.webmanifest"):
    with open(name, "w", encoding="utf-8") as f:
        f.write(body)

if os.path.exists("index.html"):
    html = open("index.html", encoding="utf-8").read()
    html = html.replace("./manifest.webmanifest", "./manifest.json")
    # 图标改成同源本地文件：iOS/安卓添加到主屏时才能正确取图标
    html = html.replace("https://aka.doubaocdn.com/s/KLI4bATZlO", "./icon192.png")
    html = html.replace("https://aka.doubaocdn.com/s/cORPSJzHa5", "./icon512.png")
    html = html.replace("https://aka.doubaocdn.com/s/OZ1lJ57BVU", "./icon512.png")
    html = re.sub(r'<link rel="manifest"[^>]*>', '<link rel="manifest" href="./manifest.json">', html)
    open("index.html", "w", encoding="utf-8").write(html)

print("icons:", [i["src"] for i in icons])
