# 給 Claude Code 的說明

這個 repo 是「勤務執行系統」的入口頁（https://comfort527.github.io/ ，公開網站），回覆一律用繁體中文。

- 入口頁連到四個工具：/road-table-editor/、/duty-request-site/、/survey-record-site/、/guard-route-workbench/。各工具頁首也有切換列連回這裡（`/`）；改網址時兩邊都要改，切換列程式正本在私人 repo road-table-data 的 `_共用/duty-nav.js`。
- 入口頁會讀寫共用雲端設定 `localStorage['road-editor-cloud:v1']`（`{ token, repo, ... }`），不要改格式。
- 公開 repo：**不放個資、密碼或權杖**。
- 改之前先拉最新 main。**只有使用者明說「部署」才合併或推到 main**（推上 main 就會上線）。
