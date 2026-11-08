import tkinter as tk

window = tk.Tk()
window.title('두 수 더하기')
window.geometry('320x240')


def add_num():
    
    result_label.config(text=f"결과: {int(num1_entry.get()) + int(num2_entry.get())}")


tk.Label(window, text="첫번째 수").pack(pady=5)
num1_entry = tk.Entry(window, width=10)
num1_entry.pack()

tk.Label(window, text="두번째 수").pack(pady=5)
num2_entry = tk.Entry(window, width=10)
num2_entry.pack()

tk.Button(window, text="더하기", command=add_num).pack(pady=10)

result_label = tk.Label(window, text="결과:  ", font=("맑은 고딕", 13, 'bold'), fg='green')
result_label.pack()


window.mainloop()
