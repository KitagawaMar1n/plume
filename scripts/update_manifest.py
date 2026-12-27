#!/usr/bin/env python3
"""把刚发布的版本写进 update.json。

依赖环境变量：VER（版本名）、CODE（versionCode）、SHA（安装包 sha256）、
GITHUB_REPOSITORY（由 Actions 提供，形如 owner/repo）。
"""
import json
import os

ver = os.environ["VER"]
code = os.environ["CODE"]
sha = os.environ.get("SHA", "")
repo = os.environ["GITHUB_REPOSITORY"]

notes = ""
for candidate in ("apk/notes.md", "apk/notes.txt"):
    if os.path.exists(candidate):
        with open(candidate, encoding="utf-8") as f:
            notes = f.read().strip()
        break

with open("update.json", encoding="utf-8") as f:
    data = json.load(f)

data["versionCode"] = int(code)
data["versionName"] = ver
data["apkUrl"] = (
    f"https://github.com/{repo}/releases/download/v{ver}/PlumeBrowser-{ver}.apk"
)
data["notes"] = notes
if sha:
    data["sha256"] = sha

with open("update.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(json.dumps(data, ensure_ascii=False, indent=2))
