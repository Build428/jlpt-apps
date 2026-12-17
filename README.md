# 日檢幫手 App

- `reference/`：N5～N1 參考書閱讀 App（內容來源 `content/*.md`，由 `scripts/build-reference.mjs` 轉成 `books.json`）
- `vocab/`：單字文法背誦書（記憶卡、儀表板、每日本機通知）
- `site/`：GitHub Pages 下載頁

推到 `main` 後，GitHub Actions 會建出兩個 APK 並把網頁版與 APK 一起發佈到 GitHub Pages。

更新內容：改 `content/*.md` 或 `vocab/www/data.json` 後推上去即可。
