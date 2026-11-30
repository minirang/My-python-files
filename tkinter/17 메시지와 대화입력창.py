import tkinter as tk
from tkinter import messagebox


window = tk.Tk()
window.title("알림창 띄우기")
window.geometry("260x150")


def show_info():
    messagebox.showinfo("알림", "버튼을 잘 눌렀어요!")
    messagebox.showwarning("경고", "버튼을 잘못 눌렀어요!")
    messagebox.showerror("오류", "버튼을 못 눌렀어요!")


def confirm_exit():
    answer = messagebox.askyesno("종료 확인", "정말 종료할까요?")
    if answer:
        answer = messagebox.askyesno("진짜 종료 확인", "정말로 종료할까요?")
        if answer:
            answer = messagebox.askyesno("최종 종료 확인", "진짜로 종료할까요?")
            if answer:
                messagebox.showinfo("알림", "곧 종료될겁니다...")
                window.destroy()

            else:
                messagebox.showinfo("알림", "취소되었습니다.")
        else:
            messagebox.showinfo("알림", "취소되었습니다.")
    else:
        messagebox.showinfo("알림", "취소되었습니다.")


tk.Button(window, text="알림 보기", command=show_info).pack(pady=10)
tk.Button(window, text="나가기", command=confirm_exit).pack(pady=10)


window.mainloop()
