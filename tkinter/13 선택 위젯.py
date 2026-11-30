import tkinter as tk


window = tk.Tk()
window.title("좋아하는 계절")
window.geometry("300x240")


def check_selection():
    selected = []
    if spring_var.get():
        selected.append("봄")

    if summer_var.get():
        selected.append("여름")

    if fall_var.get():
        selected.append("가을")

    if winter_var.get():
        selected.append("겨울")

    result_label.config(text="선택한 계절: " + ", ".join(selected))


spring_var = tk.BooleanVar()
summer_var = tk.BooleanVar()
fall_var = tk.BooleanVar()
winter_var = tk.BooleanVar()

tk.Checkbutton(window, text="봄", variable = spring_var).pack(anchor="w", padx=30)
tk.Checkbutton(window, text="여름", variable = summer_var).pack(anchor="w", padx=30)
tk.Checkbutton(window, text="가을", variable = fall_var).pack(anchor="w", padx=30)
tk.Checkbutton(window, text="겨울", variable = winter_var).pack(anchor="w", padx=30)

tk.Button(window, text="확인", command=check_selection).pack(pady=10)

result_label = tk.Label(window, text="", fg="blue")
result_label.pack()


window.mainloop()
###################################
root = tk.Tk()
root.title("다크/라이트모드")
root.geometry("300x160")


def toggle_dark():
    if dark_var.get():
        root.config(bg="#000")
        info_label.config(bg="#000", fg="#fff")

    else:
        root.config(bg="SystemButtonFace")
        info_label.config(bg="SystemButtonFace", fg="#000")


dark_var = tk.BooleanVar()
tk.Checkbutton(root, text="다크 모드", variable = dark_var, command = toggle_dark).pack(pady=15)

info_label = tk.Label(root, text="체크박스를 눌러 화면을 바꿔보세요.")
info_label.pack()


root.mainloop()
