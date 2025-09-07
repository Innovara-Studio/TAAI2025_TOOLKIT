# Teams 對話輔助器 MVP

一個基於 AI 的 Microsoft Teams 對話輔助工具，幫助您快速生成專業的回覆建議。

##  快速開始

### 推薦使用方式（文字框選版）

1. **下載並安裝依賴**
   `ash
   pip install -r requirements.txt
   `

2. **設定 API Key**
   `ash
   # 複製設定範例
   cp .env.example .env
   
   # 編輯 .env 檔案，填入您的 OpenAI API Key
   OPENAI_API_KEY=your_api_key_here
   `

3. **啟動程式**
   `ash
   # 自動版（推薦）
   python auto_teams_selector.py
   
   # 或手動版
   python teams_selector.py
   `

4. **使用方式**
   - 在 Teams 中框選對話文字
   - 按 Ctrl+C 複製
   - 程式自動生成建議（自動版）
   - 點擊複製按鈕，直接貼到 Teams

##  功能特色

###  核心功能
- **文字框選** - 直接在 Teams 中框選對話文字
- **AI 建議** - 生成保守/中性/積極三種風格的回覆
- **一鍵複製** - 直接複製建議到剪貼簿
- **自動監聽** - 自動檢測剪貼簿變化

###  三種建議風格
1. **保守** (low risk) - 謹慎、禮貌的回覆
2. **中性** (mid risk) - 平衡、專業的回覆  
3. **積極** (high risk) - 主動、積極的回覆

##  版本說明

### 1. 自動版 (uto_teams_selector.py)  **推薦**
- 自動監聽剪貼簿變化
- 框選文字後自動生成建議
- 最快速的使用體驗

### 2. 手動版 (	eams_selector.py)
- 需要手動貼上文字
- 適合需要編輯文字的場景

### 3. 完整圖形化版 (gui_text_input.py)
- 完整的圖形化介面
- 支援多行文字編輯
- 適合複雜對話分析

### 4. 原始截圖版 (python -m src.app)
- 使用 PrintScreen 熱鍵觸發
- 自動截圖和 OCR 識別
- 適合無法複製文字的場景

##  設定選項

在 .env 檔案中可以調整：

`ini
# API 設定
OPENAI_API_KEY=your_key
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o-mini

# 行為設定
AUTO_SEND=false          # 是否自動發送
DEBUG_LOG=true           # 除錯模式

# OCR 設定（僅截圖版使用）
OCR_ENGINE=tesseract
TESSERACT_CMD=C:\\Program Files\\Tesseract-OCR\\tesseract.exe

# 熱鍵設定（僅截圖版使用）
HOTKEY=print_screen
`

##  專案結構

`
teams-assistant-mvp/
 src/                    # 核心模組
    app.py             # 主程式（截圖版）
    config.py          # 設定管理
    ocr/               # OCR 處理
    llm/               # LLM 客戶端
    ui/                # 浮層 UI
    utils/             # 工具函數
 auto_teams_selector.py # 自動版（推薦）
 teams_selector.py      # 手動版
 gui_text_input.py      # 完整圖形化版
 text_input_version.py  # 簡單文字輸入版
 .env.example          # 設定範例
 README.md             # 專案說明
`

##  使用流程

### 自動版使用流程
1. **啟動程式** - 執行 python auto_teams_selector.py
2. **勾選自動模式** - 在程式中勾選「自動模式」
3. **框選文字** - 在 Teams 中框選要分析的對話
4. **複製文字** - 按 Ctrl+C 複製
5. **自動生成** - 程式自動檢測並生成建議
6. **複製建議** - 點擊複製按鈕
7. **貼到 Teams** - 在 Teams 中按 Ctrl+V 貼上

### 手動版使用流程
1. **啟動程式** - 執行 python teams_selector.py
2. **框選文字** - 在 Teams 中框選要分析的對話
3. **複製貼上** - 按 Ctrl+C 複製，然後按 Ctrl+V 貼到程式
4. **生成建議** - 點擊「生成建議」按鈕
5. **複製建議** - 點擊複製按鈕
6. **貼到 Teams** - 在 Teams 中按 Ctrl+V 貼上

##  安裝依賴

`ash
# 安裝 Python 依賴
pip install PySide6 mss pillow opencv-python pytesseract keyboard pyperclip httpx python-dotenv pydantic pywin32

# 或使用 pyproject.toml
pip install -e .

# 安裝 Tesseract OCR（僅截圖版需要）
# Windows
winget install UB-Mannheim.TesseractOCR

# 或手動下載安裝
# https://github.com/UB-Mannheim/tesseract/wiki
`

##  常見問題

### 1. 自動版不工作
- 確保勾選了「自動模式」
- 檢查剪貼簿是否有新內容
- 嘗試重新啟動程式

### 2. 建議生成失敗
- 檢查 API Key 是否正確
- 確認網路連線正常
- 查看終端錯誤訊息

### 3. 複製功能不工作
- 確保 pyperclip 模組已安裝
- 檢查系統剪貼簿權限

##  隱私說明

- 截圖僅在本地處理，不會上傳到外部服務
- 只有識別出的文字會發送到 OpenAI API
- 建議內容僅在本地顯示，不會自動發送

##  技術支援

如有問題，請檢查：
1. 所有依賴是否正確安裝
2. API Key 是否有效
3. 網路連線是否正常
4. 防火牆是否阻擋程式執行

##  授權

MIT License

---

**版本**：v0.2.0  
**更新日期**：2024年12月  
**主要改進**：新增文字框選版本，大幅提升使用體驗
