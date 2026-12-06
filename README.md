# 勤務執行系統

https://comfort527.github.io/ 的入口頁，集中連結各勤務工具，並共用一次雲端設定。

- 單一檔案 `index.html`，不需建置。
- 連結：道路表 `/road-table-editor/`、勤務申請 `/duty-request-site/`、會勘紀錄 `/survey-record-site/`、警衛路線工作台 `/guard-route-workbench/`。
- 雲端設定寫入 localStorage `road-editor-cloud:v1`（與道路表、勤務申請、會勘紀錄共用，格式 `{ ...舊設定, token, repo }`）。
- 依勤務日期整理：讀取各檔內的勤務日期（道路表／會勘 `global.date`、勤務申請 `dutyDate`），以檔案 sha 快取在 `duty-portal-cache:v1`，內容沒變不會重讀。
- 電腦版為側欄儀表板，寬度 ≤ 860px 自動切換為手機 App 版面。
- 本頁只讀取狀態，不修改任何工具或雲端資料。警衛路線工作台使用自己的加密同步。
- 安裝成 App（PWA）：`manifest.webmanifest`（id/scope 皆為 `/`，含四個工具捷徑）＋ `sw.js`（只快取入口頁自己的 `/`、`/assets/`、manifest，不攔截四個工具的路徑）。圖示 `assets/app-*.png` 由 draw 產生的四個工具圖示拼成。
- 道路表原有自己的 PWA（id `/road-table-editor/`，SW 範圍 `/road-table-editor/`），兩者快取互不干擾；建議以「勤務系統」App 為主。
