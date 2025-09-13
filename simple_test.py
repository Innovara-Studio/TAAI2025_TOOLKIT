#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import time
from src.llm.client import generate_replies
from src.config import Settings

def main():
    print("🚀 簡化測試 - 直接測試 LLM 功能")
    print("=" * 50)
    
    settings = Settings()
    print(f"✅ 設定載入成功")
    print(f"🔑 API Key: {settings.OPENAI_API_KEY[:20]}...")
    
    # 使用固定的測試文字
    test_text = "主管：專案進度如何？預計什麼時候可以完成？"
    print(f"📝 測試文字: {test_text}")
    
    try:
        print("\n🤖 正在生成 LLM 建議...")
        start_time = time.time()
        suggestions = generate_replies(test_text, settings)
        end_time = time.time()
        
        print(f"⏱️  生成時間: {end_time - start_time:.2f} 秒")
        
        print("\n" + "=" * 50)
        print("💡 LLM 建議結果:")
        print("=" * 50)
        print(f"📊 生成 {len(suggestions)} 個建議")
        
        for i, suggestion in enumerate(suggestions, 1):
            tone = suggestion.get("tone", "未知")
            risk = suggestion.get("risk_level", "未知")
            reply = suggestion.get("reply", "")
            print(f"\n{i}. [{tone} / {risk}]")
            print(f"   {reply}")
        
        print("\n" + "=" * 50)
        print("✅ LLM 功能正常！")
        
        # 測試浮層
        print("\n🖥️  測試浮層顯示...")
        test_overlay(suggestions, settings)
        
    except Exception as e:
        print(f"❌ 錯誤: {e}")
        import traceback
        traceback.print_exc()

def test_overlay(suggestions, settings):
    try:
        from PySide6.QtWidgets import QApplication
        from src.ui.overlay import SuggestionOverlay
        
        app = QApplication(sys.argv)
        overlay = SuggestionOverlay(settings)
        overlay.show_suggestions(suggestions)
        print("✅ 浮層已顯示！")
        print("請點擊建議按鈕測試功能")
        print("按 Ctrl+C 退出")
        
        # 保持程式運行
        try:
            app.exec()
        except KeyboardInterrupt:
            print("\n👋 程式結束")
            
    except Exception as e:
        print(f"❌ 浮層顯示失敗: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
