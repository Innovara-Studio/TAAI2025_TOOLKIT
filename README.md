# Teams 對話輔助器 MVP

## 專案概述

Teams 對話輔助器是一個基於 Python 的桌面應用程式，旨在協助使用者在 Microsoft Teams 中進行更有效的職場溝通。透過 PrintScreen 熱鍵觸發，系統會自動擷取螢幕畫面、進行 OCR 文字識別，並使用 LLM 生成三種不同風格的回覆建議。

## 功能特色

- **一鍵觸發**：使用 PrintScreen 熱鍵快速啟動
- **智能 OCR**：支援中英文文字識別
- **AI 建議**：生成保守、中性、積極三種風格的回覆建議
- **浮層顯示**：非侵入式的建議顯示介面
- **一鍵貼上**：自動複製並貼上建議到 Teams 輸入框
- **安全設計**：預設不自動送出，需人工確認

## 系統需求

- Windows 10/11
- Python 3.10 或更高版本
- 至少 4GB RAM
- 網路連線（用於 LLM API 呼叫）

## 安裝指南

### 1. 環境準備

`ash
# 建立虛擬環境
python -m venv .venv

# 啟動虛擬環境
.venv\Scripts\activate

# 升級 pip
pip install -U pip
`

### 2. 安裝依賴

`ash
# 安裝專案依賴
pip install -e .

# 或手動安裝
pip install PySide6 mss pillow opencv-python pytesseract keyboard pyperclip httpx python-dotenv pydantic pywin32
`

### 3. 安裝 Tesseract OCR

1. 下載 Tesseract OCR：https://github.com/tesseract-ocr/tesseract
2. 安裝時選擇繁體中文語料包（chi_tra）
3. 記住安裝路徑（預設：C:\Program Files\Tesseract-OCR\tesseract.exe）

### 4. 設定環境變數

`ash
# 複製環境變數範本
copy .env.example .env
`

編輯 .env 檔案：

`ini
# OpenAI 相容端點
OPENAI_API_KEY=your_api_key_here
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o-mini

# 行為控制
AUTO_SEND=false
DEBUG_LOG=false

# OCR 設定
OCR_ENGINE=tesseract
TESSERACT_CMD=C:\\Program Files\\Tesseract-OCR\\tesseract.exe

# 其他
HOTKEY=print_screen
`

## 使用指南

### 啟動應用程式

`ash
python -m src.app
`

### 基本操作流程

1. **啟動程式**：執行上述命令後，程式會在背景運行
2. **觸發擷取**：在 Teams 對話視窗中按下 PrintScreen
3. **等待處理**：系統會自動進行 OCR 和 LLM 分析
4. **查看建議**：右下角會出現浮層顯示三種建議
5. **選擇建議**：點擊任一建議按鈕
6. **自動貼上**：建議會自動複製到剪貼簿並貼上到 Teams 輸入框

### 建議類型說明

- **保守建議**：風險較低，較為謹慎的回覆方式
- **中性建議**：平衡的回覆方式，適合一般情況
- **積極建議**：較為主動的回覆方式，可能風險較高

## 技術架構

### 專案結構

`
teams-assistant-mvp/
 README.md                 # 專案說明
 pyproject.toml           # 專案配置
 .env.example             # 環境變數範本
 src/
    app.py               # 主程式入口
    config.py            # 設定管理
    ocr/
       ocr.py          # OCR 處理模組
    llm/
       client.py       # LLM 客戶端
    ui/
       overlay.py      # 浮層 UI
    utils/
       capture.py      # 螢幕擷取
       hotkey.py       # 熱鍵監聽
       paste.py        # 貼上功能
    prompts/
        reply_prompt.txt # LLM 提示詞
`

### 核心模組說明

#### 1. 主程式 (app.py)
- 應用程式入口點
- 管理熱鍵監聽和 UI 顯示
- 協調各模組間的資料流

#### 2. 設定管理 (config.py)
- 使用 Pydantic 進行設定驗證
- 支援環境變數載入
- 提供預設值設定

#### 3. OCR 處理 (ocr/ocr.py)
- 支援 Tesseract OCR
- 中英文混合識別
- 錯誤處理和回退機制

#### 4. LLM 客戶端 (llm/client.py)
- OpenAI 相容 API 支援
- 提示詞模板管理
- JSON 回應解析和容錯

#### 5. 浮層 UI (ui/overlay.py)
- 基於 PySide6 的現代化 UI
- 非侵入式顯示設計
- 自動隱藏和位置管理

#### 6. 工具模組 (utils/)
- **capture.py**：螢幕擷取功能
- **hotkey.py**：全域熱鍵監聽
- **paste.py**：剪貼簿和鍵盤模擬

## 配置選項

### 環境變數說明

| 變數名 | 說明 | 預設值 | 範例 |
|--------|------|--------|------|
| OPENAI_API_KEY | OpenAI API 金鑰 | 空字串 | sk-xxxx |
| OPENAI_BASE_URL | API 基礎 URL | https://api.openai.com/v1 | https://api.openai.com/v1 |
| OPENAI_MODEL | 使用的模型 | gpt-4o-mini | gpt-4o-mini |
| AUTO_SEND | 是否自動送出 | alse | 	rue/alse |
| DEBUG_LOG | 除錯日誌 | alse | 	rue/alse |
| OCR_ENGINE | OCR 引擎 | 	esseract | 	esseract |
| TESSERACT_CMD | Tesseract 執行檔路徑 | 預設路徑 | C:\\Program Files\\Tesseract-OCR\\tesseract.exe |
| HOTKEY | 觸發熱鍵 | print_screen | print_screen |

### 支援的 LLM 服務

- OpenAI API
- Azure OpenAI
- 其他 OpenAI 相容服務（如 GPT-OSS、自架服務）

## 故障排除

### 常見問題

#### 1. OCR 無法識別中文
**問題**：OCR 只識別英文，無法識別中文
**解決方案**：
- 確認已安裝 Tesseract 繁體中文語料包
- 檢查 TESSERACT_CMD 路徑是否正確
- 重新安裝 Tesseract 並選擇中文語料

#### 2. 浮層不顯示
**問題**：按下 PrintScreen 後沒有浮層出現
**解決方案**：
- 確認程式正在運行（檢查工作管理員）
- 檢查防毒軟體是否阻擋
- 嘗試 Alt+Tab 切換到程式視窗
- 啟用 DEBUG_LOG=true 查看錯誤訊息

#### 3. 無法貼上到 Teams
**問題**：點擊建議後沒有貼上到 Teams
**解決方案**：
- 確認 Teams 輸入框有焦點
- 檢查剪貼簿權限
- 嘗試手動點擊 Teams 輸入框後再點選建議
- 確認 pyperclip 和 keyboard 模組正常運作

#### 4. LLM API 錯誤
**問題**：API 呼叫失敗或回應錯誤
**解決方案**：
- 檢查 API 金鑰是否正確
- 確認網路連線正常
- 檢查 API 額度是否充足
- 驗證 OPENAI_BASE_URL 設定

#### 5. 熱鍵衝突
**問題**：PrintScreen 被其他程式占用
**解決方案**：
- 修改 .env 中的 HOTKEY 設定
- 關閉其他可能使用 PrintScreen 的程式
- 使用管理員權限執行

### 除錯模式

啟用除錯模式以獲取詳細的錯誤資訊：

`ini
DEBUG_LOG=true
`

除錯資訊會顯示在控制台中，包括：
- OCR 識別結果
- API 呼叫狀態
- 錯誤堆疊追蹤

## 安全考量

### 資料隱私
- 預設不儲存擷取的畫面
- OCR 文字僅用於 LLM 分析
- 可設定本地 LLM 避免資料上傳

### 使用建議
- 避免在敏感對話中使用
- 定期檢查 API 使用量
- 確保網路連線安全

## 開發指南

### 本地開發

`ash
# 安裝開發依賴
pip install -e ".[dev]"

# 程式碼格式化
black src/
ruff check src/

# 執行測試
python -m src.app
`

### 擴充功能

#### 1. 新增 OCR 引擎
在 src/ocr/ocr.py 中新增引擎支援：

`python
def _ocr_easyocr(img: Image.Image, settings: Settings) -> str:
    import easyocr
    reader = easyocr.Reader(['ch_sim', 'en'])
    result = reader.readtext(img)
    return ' '.join([item[1] for item in result])
`

#### 2. 自訂提示詞
修改 src/prompts/reply_prompt.txt 來調整 LLM 行為。

#### 3. 新增 UI 功能
在 src/ui/overlay.py 中擴充浮層功能。

## 授權條款

MIT License

## 貢獻指南

1. Fork 專案
2. 建立功能分支
3. 提交變更
4. 發起 Pull Request

## 更新日誌

### v0.1.0
- 初始版本發布
- 基本 OCR 和 LLM 整合
- 浮層 UI 實現
- 熱鍵觸發功能

## 聯絡資訊

如有問題或建議，請透過 GitHub Issues 聯繫。

---

**注意**：本工具僅供學習和個人使用，請遵守相關法律法規和公司政策。
