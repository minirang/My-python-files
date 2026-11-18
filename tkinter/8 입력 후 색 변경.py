import tkinter as tk
import _tkinter

def change_bg():
    color = color_entry.get()
    info.config(text="")
    try:
        window.config(bg=color)
        info.config(bg=color)

    except _tkinter.TclError:
        info.config(text="그런 색 없어요", fg='red')
        window.config(bg=defaultbg)
        info.config(bg=defaultbg)

    color_entry.delete(0, tk.END)


window = tk.Tk()
window.title("색깔 입력하기")
window.geometry("320x200")
defaultbg = window.cget('bg')

tk.Label(window, text="좋아하는 색 이름을 영어로 입력하세요").pack(pady=5)
tk.Label(window, text="(예: pink, skyblue, yellow)", fg="gray").pack()

color_entry = tk.Entry(window, width=15)
color_entry.pack(pady=10)

tk.Button(window, text="배경색 바꾸기", command=change_bg).pack()
info = tk.Label(window, text="")
info.pack(pady=10)

window.mainloop()
