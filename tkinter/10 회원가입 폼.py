import tkinter as tk


w = tk.Tk()
w.title('회원가입 폼')
w.geometry('300x150')

tk.Label(w, text='이름').grid(row=0, column=0, padx=10, pady=10)
tk.Entry(w).grid(row=0, column=1, padx=10, pady=10)

tk.Label(w, text='전화번호').grid(row=1, column=0, padx=10, pady=10)
tk.Entry(w).grid(row=1, column=1, padx=10, pady=10)

tk.Button(w, text='가입하기').grid(row=2, column=0, columnspan=2, pady=10)


w.mainloop()
