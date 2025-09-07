#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
from PySide6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QPushButton, QTextEdit, QLabel, QHBoxLayout, QMessageBox
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPixmap, QFont
import keyboard
import threading
from src.utils.capture import capture_active_or_full
from src.ocr.ocr import ocr_to_text
from src.llm.client import generate_replies
from src.config import Settings

class OCRTestWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.settings = Settings()
        self.setup_ui()
        self.setup_hotkey()
        
    def setup_ui(self):
        self.setWindowTitle("Teams 對話輔助器 - OCR 測試工具")
        self.setGeometry(100, 100, 800, 600)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        
        # 標題
        title = QLabel("OCR 測試工具")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # 說明文字
        instruction = QLabel("按 PrintScreen 鍵截圖，或點擊下方按鈕手動截圖")
        instruction.setAlignment(Qt.AlignCenter)
        layout.addWidget(instruction)
        
        # 按鈕區域
        button_layout = QHBoxLayout()
        
        self.capture_btn = QPushButton("手動截圖")
        self.capture_btn.clicked.connect(self.manual_capture)
        button_layout.addWidget(self.capture_btn)
        
        self.test_llm_btn = QPushButton("測試 LLM")
        self.test_llm_btn.clicked.connect(self.test_llm)
        button_layout.addWidget(self.test_llm_btn)
        
        self.clear_btn = QPushButton("清除結果")
        self.clear_btn.clicked.connect(self.clear_results)
        button_layout.addWidget(self.clear_btn)
        
        layout.addLayout(button_layout)
        
        # OCR 結果顯示
        ocr_label = QLabel("OCR 識別結果：")
        ocr_label.setFont(QFont("Arial", 12, QFont.Bold))
        layout.addWidget(ocr_label)
        
        self.ocr_text = QTextEdit()
        self.ocr_text.setMaximumHeight(150)
        self.ocr_text.setPlaceholderText("OCR 識別的文字將顯示在這裡...")
        layout.addWidget(self.ocr_text)
        
        # LLM 結果顯示
        llm_label = QLabel("LLM 建議結果：")
        llm_label.setFont(QFont("Arial", 12, QFont.Bold))
        layout.addWidget(llm_label)
        
        self.llm_text = QTextEdit()
        self.llm_text.setPlaceholderText("LLM 生成的建議將顯示在這裡...")
        layout.addWidget(self.llm_text)
        
        # 狀態標籤
        self.status_label = QLabel("準備就緒 - 按 PrintScreen 鍵或點擊手動截圖")
        self.status_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.status_label)
        
    def setup_hotkey(self):
        def hotkey_callback():
            self.capture_and_process()
        
        # 在背景執行緒中設定熱鍵
        def setup_hotkey_thread():
            keyboard.add_hotkey("print_screen", hotkey_callback)
            keyboard.wait()
        
        hotkey_thread = threading.Thread(target=setup_hotkey_thread, daemon=True)
        hotkey_thread.start()
        
    def manual_capture(self):
        self.capture_and_process()
        
    def capture_and_process(self):
        try:
            self.status_label.setText("正在截圖...")
            self.status_label.repaint()
            
            # 截圖
            img = capture_active_or_full()
            self.status_label.setText("正在進行 OCR 識別...")
            self.status_label.repaint()
            
            # OCR 識別
            text = ocr_to_text(img, self.settings)
            
            # 顯示 OCR 結果
            self.ocr_text.setText(text)
            self.status_label.setText(f"OCR 完成 - 識別到 {len(text)} 個字元")
            
            # 如果識別到文字，自動測試 LLM
            if text and len(text.strip()) > 5:
                self.test_llm_with_text(text)
            else:
                self.llm_text.setText("OCR 未識別到足夠的文字，無法測試 LLM")
                
        except Exception as e:
            self.status_label.setText(f"錯誤：{str(e)}")
            QMessageBox.critical(self, "錯誤", f"處理過程中發生錯誤：{str(e)}")
            
    def test_llm_with_text(self, text):
        try:
            self.status_label.setText("正在生成 LLM 建議...")
            self.status_label.repaint()
            
            # 生成 LLM 建議
            suggestions = generate_replies(text, self.settings)
            
            # 顯示 LLM 結果
            result_text = f"原始文字：{text[:200]}...\n\n"
            result_text += f"生成 {len(suggestions)} 個建議：\n\n"
            
            for i, suggestion in enumerate(suggestions, 1):
                tone = suggestion.get("tone", "未知")
                risk = suggestion.get("risk_level", "未知")
                reply = suggestion.get("reply", "")
                result_text += f"{i}. [{tone} / {risk}]\n{reply}\n\n"
            
            self.llm_text.setText(result_text)
            self.status_label.setText("LLM 測試完成！")
            
        except Exception as e:
            self.llm_text.setText(f"LLM 測試失敗：{str(e)}")
            self.status_label.setText(f"LLM 錯誤：{str(e)}")
            
    def test_llm(self):
        text = self.ocr_text.toPlainText()
        if not text or len(text.strip()) < 5:
            QMessageBox.warning(self, "警告", "請先進行 OCR 識別，或手動輸入測試文字")
            return
        self.test_llm_with_text(text)
        
    def clear_results(self):
        self.ocr_text.clear()
        self.llm_text.clear()
        self.status_label.setText("結果已清除 - 按 PrintScreen 鍵或點擊手動截圖")

def main():
    app = QApplication(sys.argv)
    window = OCRTestWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
