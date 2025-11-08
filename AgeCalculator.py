import tkinter as tk

root = tk.Tk()
root.title("Age Calculator App")
root.configure(bg="white")

title_label = tk.Label(root, text="Type Your Birth Year in the Text Box Below", font=("TkDefaultFont", 20, "bold"), bg="white")
title_label.grid(row=0, column=0, sticky = "n", pady=20)

age_entry = tk.Entry(root)
age_entry.grid(row=1, column=0, pady=5)

def enter():
    birth_year = age_entry.get()  
    if birth_year.isdigit():
        birth_year = int(birth_year)
        age = 2025 - birth_year
        age_label = tk.Label(root, text=f"You are {age} years old", bg="white")
        age_label.grid(row=3, column=0)
    else:
        age_label = tk.Label(root, text="Please enter a valid year", bg="white")
        age_label.grid(row=3, column=0)

submit_button = tk.Button(root, text="Enter", bg="red", fg="white", command=enter)
submit_button.grid(row=2, column=0, pady=5)

root.mainloop()