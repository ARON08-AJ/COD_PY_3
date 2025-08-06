import tkinter as tk
import random
import string

def generate_password():
    length = int(length_entry.get())
    characters = ""
    if var1.get():
        characters += string.ascii_lowercase
    if var2.get():
        characters += string.ascii_uppercase
    if var3.get():
        characters += string.digits
    if var4.get():
        characters += string.punctuation

    if characters:
        password = ''.join(random.choice(characters) for _ in range(length))
        result_entry.delete(0, tk.END)
        result_entry.insert(0, password)
    else:
        result_entry.delete(0, tk.END)
        result_entry.insert(0, "Select at least one option!")

root = tk.Tk()
root.title("Password Generator")
root.geometry("500x400")
root.configure(bg="light yellow")

title = tk.Label(root, text="PASSWORD GENERATOR", font=("Arial", 20, "bold"),fg="blue", bg="light yellow")
title.pack(pady=20)

frame = tk.Frame(root, bg="light yellow")
frame.pack(pady=10)

length_label = tk.Label(frame, text="Password Length:", font=("Arial", 14), bg="light yellow")
length_label.grid(row=0, column=0, padx=10, pady=10)

length_entry = tk.Entry(frame, font=("Arial", 14), width=10)
length_entry.grid(row=0, column=1, padx=10)

var1 = tk.BooleanVar()
var2 = tk.BooleanVar()
var3 = tk.BooleanVar()
var4 = tk.BooleanVar()

tk.Checkbutton(root, text="Include Lowercase", variable=var1, font=("Arial", 12), bg="light yellow").pack()
tk.Checkbutton(root, text="Include Uppercase", variable=var2, font=("Arial", 12), bg="light yellow").pack()
tk.Checkbutton(root, text="Include Numbers", variable=var3, font=("Arial", 12), bg="light yellow").pack()
tk.Checkbutton(root, text="Include Symbols", variable=var4, font=("Arial", 12), bg="light yellow").pack()

generate_btn = tk.Button(root, text="Generate Password", font=("Arial", 14), bg="#4CAF50", fg="white", width=20, command=generate_password)
generate_btn.pack(pady=20)

result_entry = tk.Entry(root, font=("Helvetica", 14), width=40, justify='center')
result_entry.pack(pady=10)

root.mainloop()
