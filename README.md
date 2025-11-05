# asia-iptv-public
**自动更新 - 东南亚 + 港台 合法公开 IPTV 源（模板）**

## 说明
这个仓库模板会每天自动从公开源（如 iptv-org）和我们预置的免代理官方流抓取并合并为 `playlist/asia_public.m3u`。
你可以 Fork 本仓库并启用 GitHub Actions 来获得自动更新的 `.m3u` 链接，直接导入影视仓、VLC、Kodi 等 IPTV 播放器。

## 使用步骤
1. Fork 本仓库到你的账号。
2. 在仓库设置启用 Actions（一般默认允许）。
3. 等待 Actions 运行完毕，或手动在 Actions 页面触发一次 `Auto Update IPTV` 工作流。
4. 生成的播放列表路径（Raw HTTP 链接）格式：
   `https://raw.githubusercontent.com/<你的用户名>/asia-iptv-public/main/playlist/asia_public.m3u`

## 注意事项
- 本仓库仅收录 **官方/公开** 的直播流。如果某些源地域受限，可能无法在你所在地区直接播放。
- 如果你要添加或移除频道，可编辑 `update.py` 中的 `EXTRA` 列表或向 `playlist` 目录中提交自定义 `.m3u` 文件。
- 请遵守所在国家/地区的版权与使用法规。
