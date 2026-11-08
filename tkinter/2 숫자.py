import tkinter as tk

window = tk.Tk()
window.title("숫자 조절기")
window.geometry("320x190")

number = 0


def up():
    global number
    number += 1
    number_label.config(text=f'현재 숫자 : {number}')


def down():
    global number
    number -= 1
    number_label.config(text=f"현재 숫자: {number}")


number_label = tk.Label(window, text="현재 숫자: 0", font=("맑은 고딕", 16, 'bold'))
number_label.pack(pady=25)

up_btn = tk.Button(window, text="+1", width=10, command=up)
up_btn.pack(side="left", padx=50)

down_btn = tk.Button(window, text="-1", width=10, command=down)
down_btn.pack(side="left")


window.mainloop()
