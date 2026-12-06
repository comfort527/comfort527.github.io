# 給 Claude Code 的說明

這個 repo 是「勤務執行系統」的入口頁（https://comfort527.github.io/ ，公開網站），回覆一律用繁體中文。

- 入口頁連到四個工具：/road-table-editor/、/duty-request-site/、/survey-record-site/、/guard-route-workbench/。各工具頁首也有切換列連回這裡（`/`）；改網址時兩邊都要改，切換列程式正本與系統整合說明在使用者的私人 repo。
- 入口頁會讀寫各工具共用的雲端設定，不要改格式。
- `vault.json` 是主密碼加密後的登入保險箱，只能由入口頁產生，不要手動修改；網頁有 CSP，新增要連的外部網站時要加進 `connect-src`。
- 公開 repo：**不放個資、密碼或權杖**。
- 改之前先拉最新 main。**只有使用者明說「部署」才合併或推到 main**（推上 main 就會上線）。
