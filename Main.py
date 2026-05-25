import tkinter as tk

running = True

def countdown(remaining_time):
    global running
    if not running:
        label.config(text="Timer stopped. Remaining time: " + str(remaining_time))
    else:
        if remaining_time <= 0:
            label.config(text="Fertig!")
            entry.config(state="normal")
        else:
            label.config(text=f"Zeit: {remaining_time}")
            root.after(1000, countdown, remaining_time - 1)

def start_countdown():
    global running
    running = True
    try:
        time = int(entry.get())
        countdown(time)
        entry.config(state="readonly")
    except ValueError:
        label.config(text="Bitte eine gültige Zahl eingeben")

def stop_countdown():
        global running
        running = False

def reset_countdown():
    global running
    running = False
    label.config(text="Bitte geben Sie hier Ihre Zeit ein")
    entry.config(textvariable=var, state="normal")


root = tk.Tk()
var = tk.StringVar(value="")
root.title("Timer")

# Label
label = tk.Label(root, text="Bitte geben Sie hier Ihre Zeit ein")
label.pack()

# Entry

entry = tk.Entry(root, textvariable=var, state="normal")
entry.pack()

# Button Start
button_start = tk.Button(root, text="Start", command=start_countdown)
button_start.pack()

# Button Stopp
button_stop = tk.Button(root, text="Stop", command=stop_countdown)
button_stop.pack()

#Reset Button

button_reset = tk.Button(root, text="Reset", command=reset_countdown)
button_reset.pack()


root.mainloop()




