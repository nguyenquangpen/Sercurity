import tkinter as tk
from datetime import datetime
from logger import save_key
from exfiltration import process_log


def on_key_press(event):
    if event.keysym == "Return":
        key = "ENTER"
    elif event.keysym == "BackSpace":
        key = "BACKSPACE"
    elif event.keysym == "space":
        key = "SPACE"
    elif event.char:
        key = event.char
    else:
        key = event.keysym
    timestamp = datetime.now().strftime("%H:%M:%S")

    save_key(timestamp, key)

    status_label.config(
        text=f"Last key: [{timestamp}] {key}"
    )


def process():
    process_log()
    root.after(30000, process)

root = tk.Tk()

root.title("Keylogger Simulation")
root.geometry("700x500")


title = tk.Label(
    root,
    text="Keylogger Simulation",
    font=("Arial", 18, "bold")
)

title.pack(pady=15)


warning = tk.Label(
    root,
    text="LAB ONLY - Only this text box is monitored",
    fg="red"
)

warning.pack()


text_box = tk.Text(
    root,
    height=15,
    width=70,
    font=("Arial", 12)
)

text_box.pack(pady=20)


text_box.bind(
    "<KeyPress>",
    on_key_press
)


status_label = tk.Label(
    root,
    text="Waiting for keyboard input..."
)

status_label.pack()

button = tk.Button(
    root,
    text="Process Log Now",
    command=process_log
)

button.pack(pady=15)


root.after(30000, process)


root.mainloop()