from tkinter import *

students = []

def create():
    students.append([roll.get(), name.get()])
    msg.config(text="Student Added")

def update():
    for s in students:
        if s[0] == roll.get():
            s[1] = name.get()
            msg.config(text="Student Updated")

def delete():
    for s in students:
        if s[0] == roll.get():
            students.remove(s)
            msg.config(text="Student Deleted")
            break

def display():
    listbox.delete(0, END)
    for s in students:
        listbox.insert(END, "Roll: " + s[0] + "  Name: " + s[1])

root = Tk()
root.title("Student ADT")
root.geometry("400x300")

Label(root, text="Student ADT System", font=("Arial", 14)).pack()

Label(root, text="Roll No").pack()
roll = Entry(root)
roll.pack()

Label(root, text="Name").pack()
name = Entry(root)
name.pack()

Button(root, text="Create", command=create).pack()
Button(root, text="Update", command=update).pack()
Button(root, text="Delete", command=delete).pack()
Button(root, text="Display", command=display).pack()

listbox = Listbox(root, width=40)
listbox.pack(pady=10)

msg = Label(root, text="")
msg.pack()

root.mainloop()
