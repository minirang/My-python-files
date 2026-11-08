import tkinter as tk
import random as rd

window = tk.Tk()
window.title('주사위')
window.geometry('300x220')


def roll_dice():
    result = rd.randint(1, 6)
    dice_label.config(text=f'주사위 : {result}')
    
    
dice_label = tk.Label(window, text=f'주사위 : ?',
                      font=('맑은 고딕', 20, 'bold'))
dice_label.pack(pady=35)

roll_btn = tk.Button(window, text="주사위 굴리기",
                     font=("맑은 고딕", 12), command=roll_dice)
roll_btn.pack()


window.mainloop()
