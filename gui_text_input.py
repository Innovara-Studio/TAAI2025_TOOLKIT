#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import time
import tkinter as tk
from tkinter import messagebox, simpledialog, scrolledtext
from src.llm.client import generate_replies
from src.config import Settings

class TextInputApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Teams 對話輔助器 - 文字輸入版")
        self.root.geometry("600x400")
        
        # 建立介面
        self.create_widgets()
        
    def create_widgets(self):
        # 標題
        title_label = tk.Label(self.root, text="Teams 對話輔助器", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # 說明文字
        desc_label = tk.Label(self.root, text="請輸入要分析的對話內容，或直接貼上 Teams 對話：")
        desc_label.pack(pady=5)
        
        # 文字輸入區域
        self.text_area = scrolledtext.ScrolledText(
            self.root, 
            height=15, 
            width=70,
            font=("Arial", 12)
        )
        self.text_area.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        # 預設文字
        default_text = """主管：專案進度如何？預計什麼時候可以完成？
同事：目前遇到一些技術難題，需要更多時間來解決。
客戶：希望能夠提前看到初步成果，可以安排會議嗎？"""
        self.text_area.insert(tk.END, default_text)
        
        # 按鈕區域
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)
        
        # 分析按鈕
        analyze_btn = tk.Button(
            button_frame, 
            text=" 生成建議", 
            command=self.analyze_text,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=20
        )
        analyze_btn.pack(side=tk.LEFT, padx=5)
        
        # 清除按鈕
        clear_btn = tk.Button(
            button_frame, 
            text=" 清除", 
            command=self.clear_text,
            bg="#f44336",
            fg="white",
            font=("Arial", 12),
            padx=20
        )
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # 退出按鈕
        exit_btn = tk.Button(
            button_frame, 
            text=" 退出", 
            command=self.root.quit,
            bg="#666666",
            fg="white",
            font=("Arial", 12),
            padx=20
        )
        exit_btn.pack(side=tk.LEFT, padx=5)
        
    def clear_text(self):
        self.text_area.delete(1.0, tk.END)
        
    def analyze_text(self):
        text = self.text_area.get(1.0, tk.END).strip()
        if not text:
            messagebox.showwarning("警告", "請輸入要分析的對話內容！")
            return
            
        # 在新視窗中顯示結果
        self.show_results(text)
        
    def show_results(self, text):
        # 建立結果視窗
        result_window = tk.Toplevel(self.root)
        result_window.title("AI 建議結果")
        result_window.geometry("800x600")
        
        # 標題
        title_label = tk.Label(result_window, text="AI 生成的回覆建議", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # 原始文字
        original_frame = tk.Frame(result_window)
        original_frame.pack(pady=10, padx=20, fill=tk.X)
        
        tk.Label(original_frame, text="原始對話：", font=("Arial", 12, "bold")).pack(anchor=tk.W)
        original_text = tk.Text(original_frame, height=4, width=80, wrap=tk.WORD)
        original_text.pack(fill=tk.X, pady=5)
        original_text.insert(tk.END, text)
        original_text.config(state=tk.DISABLED)
        
        # 生成建議
        try:
            settings = Settings()
            suggestions = generate_replies(text, settings)
            
            # 建議區域
            suggestions_frame = tk.Frame(result_window)
            suggestions_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
            
            tk.Label(suggestions_frame, text="AI 建議：", font=("Arial", 12, "bold")).pack(anchor=tk.W)
            
            for i, suggestion in enumerate(suggestions, 1):
                suggestion_frame = tk.Frame(suggestions_frame, relief=tk.RAISED, bd=1)
                suggestion_frame.pack(fill=tk.X, pady=5)
                
                tone = suggestion.get("tone", "未知")
                risk = suggestion.get("risk_level", "未知")
                reply = suggestion.get("reply", "")
                
                # 標題
                title = tk.Label(suggestion_frame, text=f"{i}. [{tone} / {risk}]", font=("Arial", 11, "bold"))
                title.pack(anchor=tk.W, padx=10, pady=5)
                
                # 內容
                content = tk.Text(suggestion_frame, height=3, width=80, wrap=tk.WORD)
                content.pack(fill=tk.X, padx=10, pady=5)
                content.insert(tk.END, reply)
                content.config(state=tk.DISABLED)
                
                # 複製按鈕
                copy_btn = tk.Button(
                    suggestion_frame, 
                    text=f" 複製 {tone} 建議", 
                    command=lambda t=reply: self.copy_to_clipboard(t)
                )
                copy_btn.pack(anchor=tk.W, padx=10, pady=5)
                
        except Exception as e:
            error_label = tk.Label(result_window, text=f"錯誤：{e}", fg="red")
            error_label.pack(pady=10)
            
    def copy_to_clipboard(self, text):
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        messagebox.showinfo("成功", "建議已複製到剪貼簿！")
        
    def run(self):
        self.root.mainloop()

def main():
    print(" Teams 對話輔助器 - 文字輸入版")
    print("=" * 50)
    
    try:
        app = TextInputApp()
        app.run()
    except Exception as e:
        print(f" 錯誤: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
