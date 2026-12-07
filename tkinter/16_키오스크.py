import tkinter as tk


window = tk.Tk()
window.title("키오스크")
window.geometry("320x600")
menu = ["시그니처버거", "불고기버거", "치즈버거", "치킨버거"]
order = []


def add_item(item):
    if item in order:
        order[order.index(item)+1]+=1
        listbox = order_listbox.get(0, tk.END)
        index = listbox.index(f"{order[order.index(item)]} x{order[order.index(item)+1]-1}")
        order_listbox.delete(index)
        order_listbox.insert(index, f"{item} x{order[order.index(item)+1]}")

    else:
        order.append(item)
        order.append(1)
        order_listbox.insert(tk.END, f"{item} x1")
    

## 그리드로 배치하기
tk.Button(window, text=menu[0], width=20, height=9,\
          command=lambda item=menu[0]: add_item(item)).grid(row=1, column=0, padx=5, pady=5)

tk.Button(window, text=menu[1], width=20, height=9,\
          command=lambda item=menu[1]: add_item(item)).grid(row=1, column=2, padx=5, pady=5)

tk.Button(window, text=menu[2], width=20, height=9,\
          command=lambda item=menu[2]: add_item(item)).grid(row=2, column=0, padx=5, pady=5)

tk.Button(window, text=menu[3], width=20, height=9,\
          command=lambda item=menu[3]: add_item(item)).grid(row=2, column=2, padx=5, pady=5)

tk.Label(window, text="주문 목록").grid(row=3, column=1)
order_listbox = tk.Listbox(window, width=45, height=15)
order_listbox.grid(row=4, column=1)


window.mainloop()
