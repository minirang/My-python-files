import tkinter as tk


def press(num):
    current = display.cget("text")
    display.config(text=current + str(num))
    
    
w = tk.Tk()
w.title('숫자 버튼판')
w.geometry("160x200")

display = tk.Label(w, text="", font=('맑은 고딕', 16), width=12, height=2, bg='white', anchor='e')
display.grid(row=0, column=0, columnspan=3, padx=5, pady=10)

row, col = 1, 0
numbers = [1,2,3,4,5,6,7,8,9]
for n in numbers:
    tk.Button(w, text=str(n), width=5,
              command=lambda n=n: press(n)).grid(row=row, column=col, padx=3, pady=3)
    col+=1
    if col > 2:
        col = 0
        row += 1

        
w.mainloop()
