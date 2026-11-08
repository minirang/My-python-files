import tkinter as tk

window = tk.Tk()
window.title("tk 연습 1")
window.geometry("300x300")

'''
label = tk.Label(window, text="안녕하세요!")
label.pack(expand=True)
'''

'''
title_label = tk.Label(window, text="tk", font=("맑은 고딕", 22, "bold"), fg="red")
title_label.pack(pady=15)
sub_label = tk.Label(window, text="연습", font=("맑은 고딕", 11, "italic", "bold"), fg="blue")
sub_label.pack()
'''

'''
c = "#fff7d6"
window.config(bg=c)
tk.Label(window, text="자기소개",
         font=("맑은 고딕", 17, "bold"), fg="white", bg="black").pack(pady=15)
tk.Label(window, text="이름: 김민성", font=("맑은 고딕", 12), bg=c).pack(anchor="w", padx=30, pady=5)
tk.Label(window, text="학년: 중1", font=("맑은 고딕", 12), bg=c).pack(anchor="w", padx=30, pady=5)
tk.Label(window, text="좋아하는 색: 민트색", font=("맑은 고딕", 12), bg=c).pack(anchor="w", padx=30, pady=5)
'''

'''
count = 0
def hello():
    global count
    count+=1
    count_label.config(text=f"당신은 {count}번 인사했습니다.")


count_label = tk.Label(window, text="당신은 0번 인사했습니다.", font=("맑은 고딕", 16, "bold"))
count_label.pack(pady=25)
tk.Button(window, text="인사하기", command=hello).pack()
'''

window.mainloop()
