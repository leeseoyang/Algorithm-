import tkinter as tk
from tkinter import messagebox

# 유클리드 호제법 함수
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def find_gcd():
    try:
        a = int(entry_a.get())
        b = int(entry_b.get())
        result = gcd(a, b)
        label_result.config(text=f"GCD = {result}")
    except ValueError:
        messagebox.showerror("Error", "숫자를 입력하세요!")

root = tk.Tk()
root.title("Euclid 최대공약수 알고리즘")
root.geometry("414x214")

entry_a = tk.Entry(root)
entry_a.insert(0, "164")
entry_a.pack(pady=5)

entry_b = tk.Entry(root)
entry_b.insert(0, "52")
entry_b.pack(pady=5)

btn = tk.Button(root, text="Find", command=find_gcd)
btn.pack(pady=5)

label_result = tk.Label(root, text="GCD = ")
label_result.pack(pady=5)

root.mainloop()
