#---TO-DO-LIST APPLICATION(GUI Version using Tkinter)
import tkinter as tk
from tkinter import messagebox

def add_task():
    task = entry.get()
    if task.strip():
        listbox.insert(tk.END,task)
        entry.delete(0,tk.END)
    else:
        messagebox.showwarning("Error","Task cannot be empty!")    

def update_task():
    try:
        index = listbox.curselection()[0]
        new_task = entry.get()
        if new_task.strip():
            listbox.delete(index)
            listbox.insert(index,new_task) 
            entry.delete(0,tk.END)
        else:
            messagebox.showwarning("Error","Updated task cannot be empty!")
    except:
        messagebox.showwarning("Error","Select a task to update!")

def mark_done():
    try:
        index = listbox.curselection()[0] 
        task = listbox.get(index)
        listbox.delete(index) 
        listbox.insert(index,"✔"+task)    
    except:
        messagebox.showwarning("Error","Select a task to mark as done!")

def delete_task():
    try:
         index = listbox.curselection()[0] 
         listbox.delete(index)
    except:
        messagebox.showwarning("Error","Select a task to delete!")

def clear_all():
    listbox.delete(0,tk.END)


#Window setup
window = tk.Tk()
window.title("Advance To-Do List")
window.geometry("380x450")

tk.Label(window, text="My To-Do List",font=("Arial",18)).pack(pady=10)
entry =tk.Entry(window, width=30,font=("Arial", 13))
entry.pack(pady=8)

tk.Button(window,text="Add task",width=15,command=add_task).pack(pady=4)
tk.Button(window,text="Update Task",width=15,command=update_task).pack(pady=4)
tk.Button(window,text="Mark as Done",width=15,command=mark_done).pack(pady=4)
tk.Button(window,text="Delete Task",width=15,command=delete_task).pack(pady=4)

listbox = tk.Listbox(window,width=40,height=12,font=("Arial",12))
listbox.pack(pady=10)
tk.Button(window,text="Clear All Taskk",width=15,command=clear_all).pack(pady=10)

window.mainloop()