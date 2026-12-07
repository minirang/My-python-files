import tkinter as tk

w = tk.Tk()
w.title("집 그리기")
w.geometry("300x280")

canvas = tk.Canvas(w, width=280, height=250, bg="#cff0ff")
canvas.pack(pady=10)

#벽
canvas.create_rectangle(80, 120, 200, 220, fill="#f5deb3")
#지붕
canvas.create_polygon(60, 120, 140, 60, 220, 120, fill="brown")
#문
canvas.create_rectangle(125, 160, 155, 220, fill="#8b4513")
#창문
canvas.create_rectangle(90, 140, 115, 165, fill="lightyellow", outline="black")


w.mainloop()
