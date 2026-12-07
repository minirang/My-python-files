import tkinter as tk


window = tk.Tk()
window.title("좋아하는 운동")
window.geometry("280x240")


def show_choice():
    result_label.config(text=f"선택한 운동: {sport_var.get()}")

    
sport_var = tk.StringVar(value = "축구")

tk.Radiobutton(window, text="축구", variable=sport_var, value="축구").pack(anchor="w", padx=40)
tk.Radiobutton(window, text="농구", variable=sport_var, value="농구").pack(anchor="w", padx=40)
tk.Radiobutton(window, text="야구", variable=sport_var, value="야구").pack(anchor="w", padx=40)
tk.Radiobutton(window, text="배드민턴", variable=sport_var, value="배드민턴").pack(anchor="w", padx=40)

tk.Button(window, text="선택 확인", command=show_choice).pack(pady=10)

result_label = tk.Label(window, text="", fg="green")
result_label.pack()


window.mainloop()
