import tkinter as tk

window = tk.Tk()
window.title('입력 받기')
window.geometry('320x200')


def greet():
    name = name_entry.get()
    result_label.config(text=f"{name}님, 안녕하세요!")


name_entry = tk.Entry(window, width=15)
name_entry.pack()

tk.Label(window, text='이름을 입력하세요:', font=("맑은 고딕", 12)).pack(pady=10)

tk.Button(window, text='인사하기', command=greet).pack(pady=10)

result_label = tk.Label(window, text="이름을 입력해보세요", font=("맑은 고딕", 13), fg="blue")
result_label.pack()


window.mainloop()
