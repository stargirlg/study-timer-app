import tkinter as tk

def countdown(i):
    if i > 0:
        label.config(text=str(i))
        root.after(1000, countdown, i-1)
    else:
        label.config(text="Done! 🐰🌸")
        start_button.config(state="normal")

def start_timer():
    start_button.config(state="disabled")
    countdown(25)

def reset_timer():
    label.config(text="Ready? 🐰")
    start_button.config(state="normal")

# Window
root = tk.Tk()
root.title("🐰 Study Pad")
root.geometry("340x460")
root.configure(bg="#fff7f9")  # very soft white-pink

# Outer frame
frame = tk.Frame(root, bg="#ffe4ec", bd=8, relief="ridge")
frame.pack(padx=15, pady=15, fill="both", expand=True)

# Title
title = tk.Label(frame, text="🐰 Focus Time",
                 font=("Comic Sans MS", 16, "bold"),
                 bg="#ffe4ec", fg="#d63384")
title.pack(pady=10)

# Screen
screen = tk.Frame(frame, bg="#fff0f5", bd=4, relief="sunken")
screen.pack(pady=15, padx=10, fill="both")

label = tk.Label(screen, text="Ready? 🐰",
                 font=("Comic Sans MS", 36, "bold"),
                 bg="#fff0f5", fg="#ff69b4")
label.pack(pady=30)

# Buttons
btn_frame = tk.Frame(frame, bg="#ffe4ec")
btn_frame.pack(pady=10)

# Start button
start_button = tk.Button(btn_frame, text="Start 🌸",
                         command=start_timer,
                         font=("Comic Sans MS", 12, "bold"),
                         bg="#ffb6c1", fg="white",
                         width=10, height=2, relief="raised", bd=4)
start_button.grid(row=0, column=0, padx=10)

# Reset button
reset_button = tk.Button(btn_frame, text="Reset 🤍",
                         command=reset_timer,
                         font=("Comic Sans MS", 12, "bold"),
                         bg="#ffd6e0", fg="#d63384",
                         width=10, height=2, relief="raised", bd=4)
reset_button.grid(row=0, column=1, padx=10)

# Run
root.mainloop()