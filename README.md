# 羽览 / Plume 更新源

这个仓库只做一件事：给「羽览」安卓客户端提供**检查更新**所需的清单和安装包。

## 目录

- `update.json`：更新清单，客户端每次点「检查更新」都会拉它
- Releases 里的 `PlumeBrowser-x.y.z.apk`：对应的安装包（文件名必须和清单里的 `apkUrl` 一致）

## 清单格式

```json
{
  "versionCode": 2,
  "versionName": "1.0.1",
  "apkUrl": "https://github.com/KitagawaMar1n/plume/releases/download/v1.0.1/PlumeBrowser-1.0.1.apk",
  "notes": "更新说明",
  "sha256": "安装包的 SHA-256（可选，用于校验）"
}
```

`versionCode` 必须大于手机上已安装版本的 versionCode，客户端才会提示更新。

## 客户端要填的地址

客户端已内置默认值，一般不用手动填。需要改的时候，在 App「关于页」长按版本号，填入下面任意一个：

- 直连：`https://raw.githubusercontent.com/KitagawaMar1n/plume/main/update.json`
- 国内加速：`https://cdn.jsdelivr.net/gh/KitagawaMar1n/plume@main/update.json`

## 发布新版的流程

1. 本地 `./release.sh 1.0.2 3 \"更新说明\"`（记得设 `APK_BASE_URL=https://github.com/KitagawaMar1n/plume/releases/download/v1.0.2`），得到 `dist/PlumeBrowser-1.0.2.apk` 和 `dist/update.json`
2. 在 Releases 新建 tag `v1.0.2`，上传 APK（文件名不要改）
3. 用第 1 步生成的 `update.json` 覆盖本仓库的 `update.json`
4. 旧版客户端点「检查更新」即可收到
