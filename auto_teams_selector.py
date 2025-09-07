#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import time
import tkinter as tk
from tkinter import messagebox, scrolledtext
from src.llm.client import generate_replies
from src.config import Settings
import pyperclip
import threading

class AutoTeamsSelector:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Teams 對話輔助器 - 自動版")
        self.root.geometry("500x350")
        self.root.attributes('-topmost', True)
        
        self.last_clipboard = ""
        self.auto_mode = False
        
        self.create_widgets()
        self.start_clipboard_monitor()
        
    def create_widgets(self):
        title_label = tk.Label(self.root, text=" Teams 對話輔助器", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # 自動模式開關
        self.auto_var = tk.BooleanVar()
        auto_check = tk.Checkbutton(self.root, text="自動模式：監聽剪貼簿變化", 
                                  variable=self.auto_var, command=self.toggle_auto_mode,
                                  font=("Arial", 11))
        auto_check.pack(pady=5)
        
        desc_label = tk.Label(self.root, text="手動模式：在 Teams 中框選文字  Ctrl+C  按 Ctrl+V", 
                             font=("Arial", 10), fg="gray")
        desc_label.pack(pady=2)
        
        # 文字顯示區域
        self.text_area = scrolledtext.ScrolledText(self.root, height=8, width=50, font=("Arial", 11))
        self.text_area.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        # 按鈕區域
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)
        
        analyze_btn = tk.Button(button_frame, text=" 生成建議", command=self.analyze_text,
                              bg="#0078d4", fg="white", font=("Arial", 12, "bold"), padx=20)
        analyze_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = tk.Button(button_frame, text=" 清除", command=self.clear_text,
                            bg="#f44336", fg="white", font=("Arial", 12), padx=20)
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # 狀態標籤
        self.status_label = tk.Label(self.root, text="等待輸入文字...", fg="gray")
        self.status_label.pack(pady=5)
        
    def toggle_auto_mode(self):
        self.auto_mode = self.auto_var.get()
        if self.auto_mode:
            self.status_label.config(text=" 自動模式已開啟，在 Teams 中複製文字即可", fg="green")
        else:
            self.status_label.config(text="等待輸入文字...", fg="gray")
            
    def start_clipboard_monitor(self):
        def monitor():
            while True:
                try:
                    current_clipboard = pyperclip.paste()
                    if current_clipboard != self.last_clipboard and self.auto_mode:
                        self.last_clipboard = current_clipboard
                        # 在主線程中更新 UI
                        self.root.after(0, lambda: self.auto_analyze(current_clipboard))
                    time.sleep(0.5)  # 每 0.5 秒檢查一次
                except:
                    pass
                    
        thread = threading.Thread(target=monitor, daemon=True)
        thread.start()
        
    def auto_analyze(self, text):
        if len(text.strip()) > 10:  # 只處理較長的文字
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(tk.END, text)
            self.status_label.config(text=" 自動檢測到新文字，正在生成建議...", fg="blue")
            self.root.update()
            
            # 延遲一下再分析，避免頻繁觸發
            self.root.after(1000, lambda: self.analyze_text())
            
    def clear_text(self):
        self.text_area.delete(1.0, tk.END)
        self.status_label.config(text="已清除文字", fg="gray")
        
    def analyze_text(self):
        text = self.text_area.get(1.0, tk.END).strip()
        if not text:
            messagebox.showwarning("警告", "請先貼上要分析的對話內容！")
            return
            
        self.status_label.config(text=" 正在生成建議...", fg="blue")
        self.root.update()
        
        try:
            settings = Settings()
            suggestions = generate_replies(text, settings)
            self.show_results(suggestions)
        except Exception as e:
            self.status_label.config(text=f" 生成失敗: {e}", fg="red")
            messagebox.showerror("錯誤", f"生成建議時發生錯誤：{e}")
            
    def show_results(self, suggestions):
        result_window = tk.Toplevel(self.root)
        result_window.title("AI 建議結果")
        result_window.geometry("700x500")
        result_window.attributes('-topmost', True)
        
        title_label = tk.Label(result_window, text=" AI 生成的回覆建議", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        suggestions_frame = tk.Frame(result_window)
        suggestions_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        for i, suggestion in enumerate(suggestions, 1):
            suggestion_frame = tk.Frame(suggestions_frame, relief=tk.RAISED, bd=2, bg="#f0f0f0")
            suggestion_frame.pack(fill=tk.X, pady=8)
            
            tone = suggestion.get("tone", "未知")
            risk = suggestion.get("risk_level", "未知")
            reply = suggestion.get("reply", "")
            
            title_frame = tk.Frame(suggestion_frame, bg="#e0e0e0")
            title_frame.pack(fill=tk.X, padx=10, pady=5)
            
            title = tk.Label(title_frame, text=f"{i}. [{tone} / {risk}]", 
                           font=("Arial", 12, "bold"), bg="#e0e0e0")
            title.pack(side=tk.LEFT)
            
            copy_btn = tk.Button(title_frame, text=" 複製", 
                               command=lambda t=reply: self.copy_to_clipboard(t),
                               bg="#4CAF50", fg="white", font=("Arial", 10))
            copy_btn.pack(side=tk.RIGHT)
            
            content = tk.Text(suggestion_frame, height=3, width=80, wrap=tk.WORD, 
                            font=("Arial", 11), bg="white")
            content.pack(fill=tk.X, padx=10, pady=5)
            content.insert(tk.END, reply)
            content.config(state=tk.DISABLED)
            
        close_btn = tk.Button(result_window, text="關閉", command=result_window.destroy,
                            bg="#666666", fg="white", font=("Arial", 12), padx=20)
        close_btn.pack(pady=10)
        
        self.status_label.config(text=" 建議生成完成！", fg="green")
            
    def copy_to_clipboard(self, text):
        pyperclip.copy(text)
        messagebox.showinfo("成功", "建議已複製到剪貼簿！\n現在可以貼到 Teams 了。")
        
    def run(self):
        self.root.mainloop()

def main():
    print(" Teams 對話輔助器 - 自動版")
    print("=" * 50)
    print("功能：")
    print("1. 手動模式：框選文字  Ctrl+C  Ctrl+V  生成建議")
    print("2. 自動模式：框選文字  Ctrl+C  自動生成建議")
    print("=" * 50)
    
    try:
        app = AutoTeamsSelector()
        app.run()
    except Exception as e:
        print(f" 錯誤: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
