import tkinter as tk


window = tk.Tk()
window.title("신호등 만들기")
window.geometry("160x320")

canvas = tk.Canvas(window, width=140, height=300, bg="#333")
canvas.pack(pady=10)


canvas.create_rectangle(20, 20, 120, 280, fill="#222")
canvas.create_oval(35, 40, 105, 110, fill="red")
canvas.create_oval(35, 120, 105, 190, fill="#4d3d00")
canvas.create_oval(35, 200, 105, 270, fill="#1a331a")

window.mainloop()
