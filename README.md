# 工作系統

https://comfort527.github.io/ 的入口頁，集中連結各勤務工具，並共用一次雲端設定。

- 單一檔案 `index.html`，不需建置。
- 連結（依序）：車行路線工作台 `/guard-route-workbench/`（原警衛路線）、道路表 `/road-table-editor/`、勤務申請 `/duty-request-site/`、會勘紀錄 `/survey-record-site/`、國外專案工作台 `/overseas-workbench/`（雲端資料夾 `國外專案/`，日期表用出發日）。
- 雲端設定存在這台裝置的瀏覽器，與道路表、勤務申請、會勘紀錄共用。
- 依勤務日期整理：讀取各檔內的勤務日期，內容沒變不會重讀。
- 登入：輸入開啟密碼一次，各工具一起解鎖（還沒上線的工具略過）（入口頁讀各工具網站的加密內容試解，成功就記在這台裝置）；同一組密碼也會打開 `vault.json`（用開啟密碼加密，只有亂碼），把雲端權杖與金鑰帶入這台裝置（只補沒有的，不覆蓋）。舊版用另一組主密碼存的保險箱，第一次登入會請你輸入一次舊主密碼，之後自動改用開啟密碼重存。更換開啟密碼時，保險箱會用新密碼重新加密，跟四個網頁一起放在私人 repo 的 `_發布暫存/`，部署時照原樣複製成本網站的 `vault.json`。國外專案由 GitHub 自動加密，換密碼時要另外到它的 Secret `PAGE_PASSWORD` 換。也可一鍵全部登出。
- 電腦版為側欄儀表板，寬度 ≤ 860px 自動切換為手機 App 版面。
- 本頁只讀取狀態，不修改任何工具或雲端資料。車行路線工作台使用自己的加密同步。
- 安裝成 App（PWA）：`manifest.webmanifest`（id/scope 皆為 `/`，含五個工具捷徑）＋ `sw.js`（只快取入口頁自己的 `/`、`/assets/`、manifest，不攔截各工具的路徑）。圖示 `assets/app-*.png` 由 draw 產生的四個工具圖示拼成。
- 道路表原有自己的 PWA（id `/road-table-editor/`，SW 範圍 `/road-table-editor/`），兩者快取互不干擾；建議以「勤務系統」App 為主。
- 共用字型：`assets/fonts/noto-sans-tc/`（思源黑體 Noto Sans TC 400／700，SIL OFL 1.1，依字元範圍切檔）。工具以 `<link rel="stylesheet" href="https://comfort527.github.io/assets/fonts/noto-sans-tc/noto-sans-tc.css">` 引用，讀不到時退回系統字型。目前沒有工具使用，保留備用。
- 共用字型：`assets/fonts/iansui/`（芫荽 Iansui 400，SIL OFL 1.1，依字元範圍切檔）。以 `<link rel="stylesheet" href="https://comfort527.github.io/assets/fonts/iansui/iansui.css">` 引用。入口頁、道路表、勤務申請、會勘紀錄（含解鎖畫面、頁首切換列）都使用；道路表、會勘紀錄表本身仍為標楷體。

## iPhone 狀態列（iOS 26 起）

- 不要再加 `apple-mobile-web-app-status-bar-style` 的 `black-translucent`：用了之後 iOS 一定在狀態列加一層模糊，改 CSS 也去不掉。
- 狀態列顏色由頁面最上方「固定（fixed／sticky）、滿版寬、不透明底色」的元素決定；入口頁開工具時就是 `#toolhost` 的深藍（與切換列同色）。`theme-color` 對這個沒有作用。
- 狀態列設定是「加入主畫面」那時記住的：改過之後要把主畫面圖示刪掉、重新加入才會生效。
