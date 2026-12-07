import tkinter as tk
from tkinter import messagebox


w = tk.Tk()
w.title('회원가입 폼')
w.geometry('300x150')


def register():
    name = name_entry.get()
    if name=="":
        messagebox.showwarning("입력 오류", "이름을 입력하세요")
        return

    answer = messagebox.askyesno("가입 확인", f"{name}님, 가입하겠습니까?")
    if answer:
        messagebox.showinfo("완료", "가입 완료")
        name_entry.delete(0, tk.END)


tk.Label(w, text='이름').grid(row=0, column=0, padx=10, pady=15)
name_entry = tk.Entry(w)
name_entry.grid(row=0, column=1, padx=10, pady=15)

tk.Button(w, text='가입하기', command=register).grid(row=2, column=0, columnspan=2, pady=10)


w.mainloop()
