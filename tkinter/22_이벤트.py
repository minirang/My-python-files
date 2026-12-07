import tkinter as tk
import random


window = tk.Tk()
window.title("무작위색 그림판")
window.geometry("500x500")
colors = ["black", "blue", "red", "orange", "yellow", "lightyellow", "darkblue", "skyblue", "gray", "pink", "brown", "purple", "green"]

def draw(event):
    x, y = event.x, event.y
    canvas.create_oval(x-3, y-3, x+3, y+3, outline="", fill=random.choice(colors))


canvas = tk.Canvas(window, width=490, height=490, bg="white")
canvas.pack(pady=10)
canvas.bind("<B1-Motion>", draw)
canvas.bind("<Button-1>", draw)


window.mainloop()
