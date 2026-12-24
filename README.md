# 日檢幫手 App

- `app/`：合併後的「日檢幫手」Android App（分頁：參考書、背誦、訊息），`scripts/assemble-app.sh` 組出 `app/www`
- `vocab/`：單字文法背誦書（記憶卡、儀表板、每日本機通知）
- `site/`：GitHub Pages 下載頁

推到 `main` 後，GitHub Actions 會建出兩個 APK 並把網頁版與 APK 一起發佈到 GitHub Pages。

更新內容：改 `content/*.md` 或 `vocab/www/data.json` 後推上去即可。
- `reference/www`、`vocab/www`：參考書與背誦書的網頁內容（App 內以分頁載入）
- `feed/inbox.json`：App「訊息」分頁的內容。用 `python3 scripts/post-message.py "標題" "內文"` 新增一則，App 開著時 3 分鐘內收到，關著時約每 15 分鐘在背景檢查並跳通知。改這個檔案不會觸發重新打包。
