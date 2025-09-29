import tkinter as tk
from tkinter import filedialog, scrolledtext
import subprocess

def 실행():
    파일경로 = filedialog.askopenfilename(filetypes=[("CandyLang 파일", "*.can")])
    if 파일경로:
        결과창.delete(1.0, tk.END)
        try:
            결과 = subprocess.check_output(["python", "실행하기.py", 파일경로], encoding="utf-8")
            결과창.insert(tk.END, 결과)
        except Exception as e:
            결과창.insert(tk.END, f"실행 오류: {e}")

root = tk.Tk()
root.title("CandyLang GUI 실행기")
root.geometry("600x400")

버튼 = tk.Button(root, text="CandyLang 실행하기", command=실행)
버튼.pack(pady=10)

결과창 = scrolledtext.ScrolledText(root, wrap=tk.WORD)
결과창.pack(expand=True, fill="both")

root.mainloop()
