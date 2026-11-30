import tkinter as tk


window = tk.Tk()
window.title("과일 선택하기")
window.geometry("260x260")


def show_selected():
    index = fruit_listbox.curselection()
    if index:
        fruit = fruit_listbox.get(index)
        result_label.config(text=f"선택한 과일: {fruit}")


fruit_listbox = tk.Listbox(window, height=6)
fruits = ['사과', '바나나', '포도', '딸기', '수박']
for i in fruits:
    fruit_listbox.insert(tk.END, i)

fruit_listbox.pack(pady=10)

tk.Button(window, text='선택 확인', command=show_selected).pack()

result_label = tk.Label(window, text="", fg="purple")
result_label.pack(pady=5)


window.mainloop()
