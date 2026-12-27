# 羽览 / Plume 更新源

这个仓库只做一件事：给「羽览」安卓客户端提供**检查更新**所需的清单和安装包。

## 目录

- `update.json`：更新清单，客户端每次点「检查更新」都会拉它（**由 Actions 自动维护，不用手改**）
- `apk/`：待发布的安装包与版本信息（往这里拖东西就会自动发版）
- `.github/workflows/publish-apk.yml`：自动发布工作流
- `scripts/update_manifest.py`：发布后回写清单的小脚本

## 日常发版（两步）

1. 本地跑 `./release.sh 1.0.3 4 "更新说明"`，得到 `dist/upload/` 目录
2. 把 `dist/upload/` 里的 **三个文件**（APK、`release.txt`、`notes.md`）拖进本仓库的 `apk/` 目录并提交

推完之后工作流会自己做：下载并校验 sha256 → 用文件名对应的 tag（如 `v1.0.3`）建 Release → 把 APK 传上去 → 用新的版本号、直链、说明、校验值回写 `update.json` 并提交。手机端不用手动改任何东西。

如果仓库里没有 `apk/PlumeBrowser-x.y.z.apk`，工作流会改为从 `apk/source-url.txt` 里的地址下载安装包（适合你已经有 CDN 的情况）。

## 清单格式

```json
{
  "versionCode": 3,
  "versionName": "1.0.2",
  "apkUrl": "https://github.com/KitagawaMar1n/plume/releases/download/v1.0.2/PlumeBrowser-1.0.2.apk",
  "notes": "更新说明",
  "sha256": "安装包的 SHA-256"
}
```

`versionCode` 必须大于手机上已安装版本的 versionCode，客户端才会提示更新。

## 客户端要填的地址

客户端已内置默认值，一般不用手动填。需要改的时候，在 App「关于页」长按版本号，填入下面任意一个：

- 直连：`https://raw.githubusercontent.com/KitagawaMar1n/plume/main/update.json`
- 国内加速：`https://cdn.jsdelivr.net/gh/KitagawaMar1n/plume@main/update.json`

## 签名提醒

所有版本的 APK 必须用同一个 keystore 签名，否则无法覆盖安装。
