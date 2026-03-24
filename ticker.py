import tkinter as tk

count = 0

def increase_count():
    global count
    count += 1
    label.config(text=f"Count: {count}")

# Create window
root = tk.Tk()
root.title("Simple Clicker")
root.geometry("300x200")

# Label to show count
label = tk.Label(root, text="Count: 0", font=("Arial", 20))
label.pack(pady=20)

# Button to increase count
button = tk.Button(root, text="Click Me", font=("Arial", 16), command=increase_count)
button.pack(pady=20)

# Start app
root.mainloop()