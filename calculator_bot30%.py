import tkinter as tk


def calculate():
    try:
        a = float(entry1.get())
        b = float(entry2.get())
        op = operation.get()

        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            if b == 0:
                result_label.config(text="Ошибка")
                return
            result = a / b
        else:
            result_label.config(text="Выберите операцию")
            return

        result_label.config(text="Ответ: " + str(result))

        f = open("history.txt", "a")
        f.write(str(a) + " " + op + " " + str(b) + " = " + str(result) + "\n")
        f.close()

    except:
        result_label.config(text="Ошибка ввода")


def show_history():
    try:
        f = open("history.txt", "r")
        text = f.read()
        f.close()

        window = tk.Toplevel(root)
        window.title("История")

        t = tk.Text(window)
        t.pack()

        t.insert(tk.END, text)

    except:
        result_label.config(text="Истории нет")


root = tk.Tk()
root.title("Calculator")

entry1 = tk.Entry(root)
entry1.pack()

entry2 = tk.Entry(root)
entry2.pack()

operation = tk.StringVar()

tk.Radiobutton(root, text="+", variable=operation, value="+").pack()
tk.Radiobutton(root, text="-", variable=operation, value="-").pack()
tk.Radiobutton(root, text="*", variable=operation, value="*").pack()
tk.Radiobutton(root, text="/", variable=operation, value="/").pack()

tk.Button(root, text="Calculate", command=calculate).pack()
tk.Button(root, text="History", command=show_history).pack()

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()
