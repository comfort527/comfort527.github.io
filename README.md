# 勤務執行系統

https://comfort527.github.io/ 的入口頁，集中連結各勤務工具，並共用一次雲端設定。

- 單一檔案 `index.html`，不需建置。
- 連結：道路表 `/road-table-editor/`、勤務申請 `/duty-request-site/`、會勘紀錄 `/survey-record-site/`、警衛路線工作台 `/guard-route-workbench/`。
- 雲端設定寫入 localStorage `road-editor-cloud:v1`（與道路表、勤務申請、會勘紀錄共用，格式 `{ ...舊設定, token, repo }`）。
- 依勤務日期整理：讀取各檔內的勤務日期（道路表／會勘 `global.date`、勤務申請 `dutyDate`），以檔案 sha 快取在 `duty-portal-cache:v1`，內容沒變不會重讀。
- 電腦版為側欄儀表板，寬度 ≤ 860px 自動切換為手機 App 版面。
- 本頁只讀取狀態，不修改任何工具或雲端資料。警衛路線工作台使用自己的加密同步。
