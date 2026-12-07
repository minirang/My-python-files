import tkinter as tk


window = tk.Tk()
window.title("기본 도형 그리기")
window.geometry("320x300")

canvas = tk.Canvas(window, width=300, height=250, bg="white")
canvas.pack(pady=10)

canvas.create_line(20, 20, 150, 20, fill="black", width=2)
canvas.create_rectangle(20, 40, 120, 100, fill="skyblue", outline="blue")
canvas.create_oval(150, 40, 230, 100, fill="pink", outline="red")
canvas.create_text(150, 130, text="글씨", font=("맑은 고딕", 12))


window.mainloop()
