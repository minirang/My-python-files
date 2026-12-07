import tkinter as tk

w = tk.Tk()
w.title('화면 배치')
w.geometry("300x200")


tk.Button(w, text="위쪽(top)").pack(side="top")
tk.Button(w, text="아래쪽(bottom)").pack(side="bottom")
tk.Button(w, text="왼쪽(left)").pack(side="left")
tk.Button(w, text="오른쪽(right)").pack(side="right")
##########################
w2 = tk.Tk()
w2.title('화면 배치')
w2.geometry("300x200")

menus = ['버거', '피자', '샐러드', '음료']

for i in menus:
    tk.Button(w2, text=i).pack(fill="x", padx=10, pady=5)


w.mainloop()
w2.mainloop()
