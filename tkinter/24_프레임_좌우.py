import tkinter as tk


window = tk.Tk()
window.title("Frame으로 좌우 영역 나누기")
window.geometry("300x220")

left_frame = tk.Frame(window, bg='white')
left_frame.pack(side="left", fill='both', expand=True)

right_frame = tk.Frame(window, bg='white')
right_frame.pack(side="left", fill='both', expand=True)

tk.Label(left_frame, text="메뉴", bg='#f0f0f0', font=('맑은 고딕', 12, 'bold')).pack(pady=10)
tk.Button(left_frame, text="홈").pack(fill='x', padx=10, pady=5)
tk.Button(left_frame, text="설정").pack(fill='x', padx=10, pady=5)

tk.Label(right_frame, text="여기에 내용이 표시됩니다.", font=('맑은 고딕', 12, 'bold')).pack(pady=40)


window.mainloop()
