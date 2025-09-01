import tkinter as tk
from tkinter import messagebox

# 팩토리얼 반복문 함수 (재귀)
def factorial(f):
    if f == 1 or f == 0:
        return 1
    else:
        return factorial(f - 1) * f
    

def find_factorial():
    try:
        a = int(entry_a.get())
        result = factorial(a)
        label_result.config(text=f"Factorial = {result}")
    except ValueError:
        messagebox.showerror("Error", "숫자를 입력하세요!")

root = tk.Tk()
root.title("Factorial 팩토리얼 반복문")
root.geometry("414x214")

entry_a = tk.Entry(root)
entry_a.insert(0, "")
entry_a.pack(pady=5)


btn = tk.Button(root, text="Find", command=find_factorial)
btn.pack(pady=5)

label_result = tk.Label(root, text="Factorial = ")
label_result.pack(pady=5)

root.mainloop()