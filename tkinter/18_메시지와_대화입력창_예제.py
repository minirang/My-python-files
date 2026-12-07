import tkinter as tk
from tkinter import messagebox


window = tk.Tk()
window.title("나이 입력받기")
window.geometry("280x160")


def submit_age():
    age = age_entry.get()
    age_entry.delete(0, tk.END)
    if age == "":
        messagebox.showwarning("입력 오류", "나이를 입력해주세요")
        return
    if not age.isdigit():
        messagebox.showerror("입력 오류", "숫자만 입력해주세요")
        return

    messagebox.showinfo("확인", f"입력한 나이는 {age}살 입니다.")


tk.Label(window, text="나이를 입력하세요:").pack(pady=10)
age_entry = tk.Entry(window, width=10)
age_entry.pack()


tk.Button(window, text="제출", command=submit_age).pack(pady=10)


window.mainloop()
