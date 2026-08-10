import tkinter as tk

notes = []


def add_note():
    note = entry.get()

    if note:
        notes.append(note)
        listbox.insert(tk.END, note)
        entry.delete(0, tk.END)


def delete_note():
    selected = listbox.curselection()

    if selected:
        index = selected[0]
        notes.pop(index)
        listbox.delete(index)


window = tk.Tk()
window.title("My Notes")
window.geometry("400x400")

title = tk.Label(
    window,
    text="My Notes",
    font=("Arial", 20)
)
title.pack(pady=10)

entry = tk.Entry(window, width=40)
entry.pack(pady=10)

add_button = tk.Button(
    window,
    text="Add Note",
    command=add_note
)
add_button.pack()

delete_button = tk.Button(
    window,
    text="Delete Note",
    command=delete_note
)
delete_button.pack(pady=5)

listbox = tk.Listbox(
    window,
    width=45,
    height=15
)
listbox.pack(pady=10)

window.mainloop()