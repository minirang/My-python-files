import tkinter as tk

def check_pw_len():
    pw = pw_entry.get()
    result_label.config(text=f"입력한 비밀번호 길이 : {len(pw)}자")


def check_pw():
    global showpw
    pw = pw_entry.get()
    if showpw == False:
        pw_entry.config(show="")
        showpw_btn.config(text="비밀번호 숨기기")
        showpw = True

    elif showpw == True:
        pw_entry.config(show="*")
        showpw_btn.config(text="비밀번호 보이기")
        showpw = False


window = tk.Tk()
window.title("비밀번호 입력창")
window.geometry("320x200")
showpw = False

tk.Label(window, text="비번 입력:").pack(pady=10)
pw_entry = tk.Entry(window, show="*", width=15)
pw_entry.pack()

tk.Button(window, text="길이확인", command=check_pw_len).pack(pady=10)
result_label = tk.Label(window, text="", fg="purple")
result_label.pack()

showpw_btn = tk.Button(window, text="비밀번호 보이기", command=check_pw)
showpw_btn.pack(pady=10)


window.mainloop()
