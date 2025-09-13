#  Teams 對話輔助器 MVP 已成功上傳到 GitHub！

##  GitHub 倉庫位置
**https://github.com/Innovara-Studio/teams-asststant-mvp**

##  上傳完成內容

### 核心功能檔案
- src/app.py - 主程式入口
- src/config.py - 設定管理
- src/llm/client.py - LLM API 客戶端
- src/ocr/ocr.py - OCR 文字識別
- src/ui/overlay.py - 浮層 UI 介面
- src/utils/ - 工具模組（熱鍵、擷取、貼上）

### 專案設定檔案
- pyproject.toml - Python 專案設定
- .env.example - 環境變數範例
- .gitignore - Git 忽略檔案
- LICENSE - MIT 授權條款

### 技術文件
- README.md - 專案說明
- 專案總覽.md - 專案總覽
- 快速開始指南.md - 快速開始指南
- API文件.md - API 文件
- 技術架構文件.md - 技術架構文件
- 操作手冊.md - 操作手冊

##  專案特色

### 核心功能
- **PrintScreen 熱鍵觸發**：按 PrintScreen 鍵即可啟動
- **OCR 文字識別**：使用 Tesseract 5.4.0 支援中英文
- **AI 建議生成**：使用 OpenAI API 生成三種回覆建議
- **浮層 UI**：美觀的浮層介面顯示建議
- **一鍵貼上**：點擊建議即可自動貼上到 Teams

### 技術架構
- **Python 3.10+**：主要開發語言
- **PySide6**：GUI 框架
- **Tesseract OCR**：文字識別引擎
- **OpenAI API**：LLM 服務
- **httpx**：HTTP 客戶端
- **keyboard**：全域熱鍵監聽

##  使用說明

### 安裝步驟
1. 克隆倉庫：git clone https://github.com/Innovara-Studio/teams-asststant-mvp.git
2. 建立虛擬環境：python -m venv .venv
3. 啟動虛擬環境：.venv\Scripts\activate
4. 安裝依賴：pip install -e .
5. 設定環境變數：複製 .env.example 為 .env 並填入 API Key
6. 安裝 Tesseract OCR：winget install -e --id UB-Mannheim.TesseractOCR

### 執行方式
`ash
python -m src.app
`

### 使用流程
1. 開啟 Microsoft Teams
2. 按下 PrintScreen 鍵
3. 等待 2-5 秒處理
4. 選擇建議並點擊
5. 建議自動貼上到 Teams

##  開發狀態

-  **核心功能**：完成
-  **OCR 整合**：完成
-  **LLM 整合**：完成
-  **UI 介面**：完成
-  **文件撰寫**：完成
-  **GitHub 上傳**：完成

##  聯絡資訊

- **GitHub 倉庫**：https://github.com/Innovara-Studio/teams-asststant-mvp
- **授權條款**：MIT License
- **開發者**：Innovara Studio

專案已準備就緒，可以開始使用或進一步開發！
