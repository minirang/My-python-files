import tkinter as tk


window = tk.Tk()
window.title("Frame으로 영역 나누기")
window.geometry("300x220")

top_frame = tk.Frame(window, bg="#ddebf7", height=60)
top_frame.pack(fill='x')

bottom_frame = tk.Frame(window, bg="white")
bottom_frame.pack(fill='both', expand=True)

bottom_frame = tk.Frame(window, bg="white")
bottom_frame.pack(fill='both', expand=True)

tk.Label(top_frame, text="나의 프로그램", font=
         ("맑은 고딕", 14, 'bold'), bg='#ddebf7').pack(pady=15)


tk.Button(bottom_frame, text="시작하기").pack(pady=20)
tk.Button(bottom_frame, text="설정").pack()

window.mainloop()
