# 華語智備通 Mandarin Teaching Studio
匿名華語備課平台，內含 9 項獨立 HTML 工具，另附課文難度分析 Python / Streamlit 版本。
所有 HTML 工具無需 API 金鑰；其中生成式 AI 功能為提示詞生成，不是直接呼叫模型。課文分析為啟發式統計，非正式詞彙分級。教師應審核語法、字源和教材程度。

## 本機使用
解壓縮後，以 Chrome 或 Edge 開啟 index.html。點選任何工具，載入範例即可測試。可複製、下載 UTF-8 TXT、列印。

## GitHub Pages 部署
1. 在 GitHub 建立公開 repository，例如 mandarin-studio（匿名評測時避免含姓名/學號的帳戶或 repo 名稱）。
2. 將本資料夾內所有檔案上傳至 main 分支根目錄，Commit changes。
3. Settings → Pages → Build and deployment → Deploy from a branch → main → /(root) → Save。
4. 等待 Pages 顯示正式網址，再開啟測試九個連結。
5. 將實際網址交至 Moodle。不要交本機 file:// 網址。

## Streamlit 部署
1. 使用同一 GitHub repository 登入 Streamlit Community Cloud，建立 New app。
2. 選擇 repository、main 分支、入口 streamlit_app.py。
3. 部署後將實際公開 Streamlit URL 填入 config.js 的 streamlitUrl 欄位，再推送 GitHub。
4. 首頁會保留 HTML 離線備援，並提供 Python 版入口。
5. 本機若需測試 Python 版：pip install -r requirements.txt，再執行 streamlit run streamlit_app.py。

## 測試與限制
- 9 項工具內附範例。工具 5 請每行輸入「項目：答案」。
- 工具 4 提供官方資源入口及待查清單，不內建未授權教材或冒充官方分級。
- 工具 3 產生圖片/影片提示詞，不實際生圖或影片。
- 工具 7 是有限規則的偏誤篩查，未觸發不代表正確。
- 工具 9 僅內建少量常見字的部件，其他需要查字典。
- 目前尚未連結帳戶、發佈 GitHub Pages 或 Streamlit Cloud。部署完成前不應把示範視為正式上線。
