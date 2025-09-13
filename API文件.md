# Teams 對話輔助器 - API 文件

## 概述

本文檔描述了 Teams 對話輔助器的內部 API 介面，包括各模組的函數、類別和方法定義。

## 核心模組 API

### 1. 主程式模組 (src/app.py)

#### 函數

##### main()
應用程式主入口點

**參數**：無

**返回值**：無

**功能**：
- 初始化設定
- 啟動熱鍵監聽執行緒
- 建立 Qt 應用程式
- 進入事件迴圈

**範例**：
`python
if __name__ == "__main__":
    main()
`

##### handle_trigger()
熱鍵觸發時的回調函數

**參數**：無

**返回值**：無

**功能**：
- 擷取螢幕畫面
- 執行 OCR 文字識別
- 呼叫 LLM 生成建議
- 顯示浮層 UI

**範例**：
`python
# 由熱鍵監聽器自動呼叫
handle_trigger()
`

### 2. 設定管理模組 (src/config.py)

#### 類別

##### Settings
設定管理類別，基於 Pydantic BaseModel

**屬性**：
- OPENAI_API_KEY: str - OpenAI API 金鑰
- OPENAI_BASE_URL: str - API 基礎 URL
- OPENAI_MODEL: str - 使用的模型名稱
- AUTO_SEND: bool - 是否自動發送
- DEBUG_LOG: bool - 是否啟用除錯日誌
- OCR_ENGINE: str - OCR 引擎類型
- TESSERACT_CMD: str - Tesseract 執行檔路徑
- HOTKEY: str - 觸發熱鍵

**方法**：
- __init__(self) - 初始化設定，從環境變數載入

**範例**：
`python
settings = Settings()
print(settings.OPENAI_API_KEY)
`

### 3. OCR 處理模組 (src/ocr/ocr.py)

#### 函數

##### ocr_to_text(img: Image.Image, settings: Settings) -> str
OCR 文字識別主函數

**參數**：
- img: Image.Image - PIL 圖片物件
- settings: Settings - 設定物件

**返回值**：
- str - 識別出的文字內容

**功能**：
- 根據設定選擇 OCR 引擎
- 執行文字識別
- 返回清理後的文字

**範例**：
`python
from PIL import Image
from src.config import Settings
from src.ocr.ocr import ocr_to_text

img = Image.open("screenshot.png")
settings = Settings()
text = ocr_to_text(img, settings)
print(text)
`

##### _ocr_tesseract(img: Image.Image, settings: Settings) -> str
Tesseract OCR 實作函數

**參數**：
- img: Image.Image - PIL 圖片物件
- settings: Settings - 設定物件

**返回值**：
- str - 識別出的文字內容

**功能**：
- 設定 Tesseract 執行檔路徑
- 執行中英文混合識別
- 處理識別錯誤

**範例**：
`python
text = _ocr_tesseract(img, settings)
`

### 4. LLM 客戶端模組 (src/llm/client.py)

#### 函數

##### generate_replies(text: str, settings: Settings) -> List[Dict]
生成回覆建議的主函數

**參數**：
- 	ext: str - 輸入文字內容
- settings: Settings - 設定物件

**返回值**：
- List[Dict] - 建議列表，每個建議包含 tone、risk_level、reply

**功能**：
- 建構提示詞
- 呼叫 LLM API
- 解析回應
- 容錯處理

**範例**：
`python
from src.llm.client import generate_replies

suggestions = generate_replies("主管詢問專案進度", settings)
for suggestion in suggestions:
    print(f"{suggestion['tone']}: {suggestion['reply']}")
`

##### _build_prompt(text: str) -> str
建構 LLM 提示詞

**參數**：
- 	ext: str - 輸入文字

**返回值**：
- str - 完整的提示詞

**功能**：
- 讀取提示詞模板
- 替換輸入變數
- 控制文字長度

**範例**：
`python
prompt = _build_prompt("對話內容")
`

### 5. 浮層 UI 模組 (src/ui/overlay.py)

#### 類別

##### SuggestionOverlay(QWidget)
建議顯示浮層類別

**方法**：

###### __init__(self, settings: Settings)
初始化浮層

**參數**：
- settings: Settings - 設定物件

**功能**：
- 設定視窗屬性
- 建立 UI 元件
- 設定樣式

**範例**：
`python
overlay = SuggestionOverlay(settings)
`

###### show_suggestions(self, suggestions: List[Dict])
顯示建議列表

**參數**：
- suggestions: List[Dict] - 建議列表

**功能**：
- 更新按鈕文字
- 顯示浮層
- 設定自動隱藏

**範例**：
`python
overlay.show_suggestions(suggestions)
`

###### on_click(self, idx: int)
處理按鈕點擊事件

**參數**：
- idx: int - 按鈕索引

**功能**：
- 取得對應建議
- 執行複製貼上
- 隱藏浮層

**範例**：
`python
# 由按鈕點擊事件自動呼叫
overlay.on_click(0)  # 選擇第一個建議
`

###### move_to_bottom_right(self)
移動浮層到右下角

**參數**：無

**返回值**：無

**功能**：
- 計算螢幕尺寸
- 設定浮層位置

**範例**：
`python
overlay.move_to_bottom_right()
`

### 6. 工具模組 (src/utils/)

#### 螢幕擷取模組 (src/utils/capture.py)

##### capture_active_or_full() -> Image.Image
擷取螢幕畫面

**參數**：無

**返回值**：
- Image.Image - PIL 圖片物件

**功能**：
- 使用 MSS 擷取螢幕
- 轉換為 PIL 格式
- 返回 RGB 模式圖片

**範例**：
`python
from src.utils.capture import capture_active_or_full

img = capture_active_or_full()
img.save("screenshot.png")
`

#### 熱鍵監聽模組 (src/utils/hotkey.py)

##### HotkeyListener
熱鍵監聽器類別

**方法**：

###### __init__(self, hotkey: str, callback: Callable)
初始化熱鍵監聽器

**參數**：
- hotkey: str - 熱鍵組合
- callback: Callable - 回調函數

**範例**：
`python
listener = HotkeyListener("print_screen", handle_trigger)
`

###### un(self)
開始監聽熱鍵

**參數**：無

**返回值**：無

**功能**：
- 註冊全域熱鍵
- 進入監聽迴圈

**範例**：
`python
listener.run()
`

#### 貼上功能模組 (src/utils/paste.py)

##### copy_and_paste(text: str, auto_send: bool = False)
複製文字並貼上

**參數**：
- 	ext: str - 要貼上的文字
- uto_send: bool - 是否自動發送（預設 False）

**返回值**：無

**功能**：
- 複製文字到剪貼簿
- 模擬 Ctrl+V 貼上
- 可選自動按 Enter 發送

**範例**：
`python
from src.utils.paste import copy_and_paste

copy_and_paste("回覆內容", auto_send=False)
`

## 資料結構定義

### 建議物件結構

`python
Suggestion = {
    "tone": str,        # 建議風格：保守、中性、積極
    "risk_level": str,  # 風險等級：low、mid、high
    "reply": str        # 具體回覆內容
}
`

### 設定物件結構

`python
Settings = {
    "OPENAI_API_KEY": str,      # API 金鑰
    "OPENAI_BASE_URL": str,     # API 基礎 URL
    "OPENAI_MODEL": str,        # 模型名稱
    "AUTO_SEND": bool,          # 自動發送
    "DEBUG_LOG": bool,          # 除錯日誌
    "OCR_ENGINE": str,          # OCR 引擎
    "TESSERACT_CMD": str,       # Tesseract 路徑
    "HOTKEY": str               # 觸發熱鍵
}
`

## 錯誤處理

### 異常類型

#### OCRException
OCR 處理相關錯誤

**屬性**：
- message: str - 錯誤訊息
- engine: str - OCR 引擎名稱

#### LLMException
LLM API 相關錯誤

**屬性**：
- message: str - 錯誤訊息
- status_code: int - HTTP 狀態碼
- pi_response: str - API 回應內容

#### UIException
UI 相關錯誤

**屬性**：
- message: str - 錯誤訊息
- component: str - 出錯的 UI 元件

### 錯誤處理策略

#### 1. 優雅降級
`python
try:
    text = ocr_to_text(img, settings)
except OCRException:
    text = "OCR 識別失敗，請重試"
`

#### 2. 重試機制
`python
for attempt in range(3):
    try:
        suggestions = generate_replies(text, settings)
        break
    except LLMException:
        if attempt == 2:
            raise
        time.sleep(1)
`

#### 3. 使用者提示
`python
try:
    overlay.show_suggestions(suggestions)
except UIException as e:
    print(f"UI 錯誤：{e.message}")
`

## 效能考量

### 1. 非同步處理
- 使用執行緒處理耗時操作
- 避免阻塞 UI 執行緒
- 提供進度回饋

### 2. 記憶體管理
- 及時釋放大型物件
- 使用生成器減少記憶體占用
- 定期清理快取

### 3. 網路優化
- 設定適當的超時時間
- 使用連線池
- 實作請求重試

## 擴充指南

### 1. 新增 OCR 引擎

`python
def _ocr_easyocr(img: Image.Image, settings: Settings) -> str:
    """EasyOCR 實作"""
    import easyocr
    reader = easyocr.Reader(['ch_sim', 'en'])
    result = reader.readtext(img)
    return ' '.join([item[1] for item in result])
`

### 2. 新增 LLM 服務

`python
def _call_azure_openai(prompt: str, settings: Settings) -> str:
    """Azure OpenAI 實作"""
    # 實作 Azure OpenAI API 呼叫
    pass
`

### 3. 自訂 UI 元件

`python
class CustomOverlay(SuggestionOverlay):
    def __init__(self, settings):
        super().__init__(settings)
        self.add_custom_features()
`

## 測試指南

### 1. 單元測試範例

`python
import unittest
from src.ocr.ocr import ocr_to_text
from src.config import Settings

class TestOCR(unittest.TestCase):
    def test_ocr_basic(self):
        settings = Settings()
        # 測試 OCR 基本功能
        pass
`

### 2. 整合測試範例

`python
def test_full_workflow():
    """測試完整工作流程"""
    # 1. 擷取螢幕
    img = capture_active_or_full()
    
    # 2. OCR 識別
    text = ocr_to_text(img, settings)
    
    # 3. LLM 生成
    suggestions = generate_replies(text, settings)
    
    # 4. UI 顯示
    overlay.show_suggestions(suggestions)
`

---

**文件版本**：v1.0  
**最後更新**：2024年9月  
**維護者**：開發團隊
