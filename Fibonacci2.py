import tkinter as tk
from tkinter import messagebox
import time

# 재귀적 방법 
def fib_recursive(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib_recursive(n-1) + fib_recursive(n-2)

# 반복문 방법 
def fib_iterative(n):
    seq = [0, 1]
    for i in range(2, n+1):
        seq.append(seq[i-1] + seq[i-2])
    return seq

def calculate_fibonacci():
    try:
        n = int(entry_n.get())
        if n < 1:
            messagebox.showerror("Error", "수를 입력하세요!")
            return
        
        # 실행 시간 측정 
        start_time = time.time()
        seq = fib_iterative(n)
        end_time = time.time()
        
        
        text_output.delete("1.0", tk.END)
        
        # 피보나치 수열 출력
        for num in seq[1:]:   
            text_output.insert(tk.END, str(num) + "\n")
        
       
        elapsed_ms = int((end_time - start_time) * 1000)
        text_output.insert(tk.END, f"실행시간 = {elapsed_ms}ms\n")
        
        label_result.config(text=f"결과 = {seq[n]}")
        
    except ValueError:
        messagebox.showerror("Error", "숫자를 입력하세요!")


root = tk.Tk()
root.title("Fibonacci 수열")
root.geometry("350x400")


label = tk.Label(root, text="피보나치 수열의 반복문과 재귀적 방법")
label.pack(pady=8)

entry_n = tk.Entry(root)
entry_n.insert(0, "")
entry_n.pack(pady=5)


btn = tk.Button(root, text="계산", command=calculate_fibonacci)
btn.pack(pady=5)


text_output = tk.Text(root, height=17, width=30)
text_output.pack(pady=5)


label_result = tk.Label(root, text="결과 = ")
label_result.pack(pady=5)

root.mainloop()
root.title("Fibonacci 수열")