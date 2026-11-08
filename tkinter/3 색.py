import tkinter as tk

window = tk.Tk()
window.title('배경색 바꾸기')
window.geometry("340x200")


def red():
	window.config(bg="red")


def green():
	window.config(bg="green")


def blue():
	window.config(bg="blue")


label = tk.Label(window, text="원하는 색 버튼을 누르세요", font=("맑은 고딕", 12, 'bold'))
label.pack(pady=20)

tk.Button(window, text="빨강", command=red).pack(side="left", padx=30)
tk.Button(window, text="초록", command=green).pack(side="left", padx=30)
tk.Button(window, text="파랑", command=blue).pack(side="left", padx=30)


window.mainloop()
