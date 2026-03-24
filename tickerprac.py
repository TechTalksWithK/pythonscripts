import tkinter as tk

#create a program that has a clicker that can increment by 1
count = 1

#interface
root = tk.Tk()

label = tk.Label(root, text="Clicker")
root.geometry("400x300")
label.pack()

button = tk.Button(root, text="Click", width=25)
button.pack()

entry = tk.Entry(root)
entry.pack()

tk.Checkbutton(root, text="Male").pack(anchor="w")
tk.Checkbutton(root, text="Female").pack(anchor="w")

root.mainloop()
