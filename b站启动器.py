import webbrowser as wb
import tkinter as tk

def run():
    url = "https://www.bilibili.com"
    wb.open_new(url)





root = tk.Tk()
root.title("B站启动器")
root.geometry('400x300')

button_start = tk.Button(root,text="press here",command=run)
button_start.pack()


root.mainloop()

