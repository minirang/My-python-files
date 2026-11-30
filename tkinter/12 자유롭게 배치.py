import tkinter as tk


window = tk.Tk()
window.title("place로 배치하기")
window.geometry("300x220")

tk.Label(window, text="★", font=("맑은 고딕", 20), fg="#e6a000").place(x=30, y=20)
tk.Label(window, text="★", font=("맑은 고딕", 20), fg="#e6a000").place(x=150, y=80)
tk.Label(window, text="★", font=("맑은 고딕", 20), fg="#e6a000").place(x=80, y=150)

tk.Label(window, text="내 마음대로 별자리 만들기", fg="gray").place(x=40, y=190)


window.mainloop()
