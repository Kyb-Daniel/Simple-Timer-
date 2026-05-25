# timer_app.py
import tkinter as tk

class TimerApp:
    def __init__(self, root):
        self.root = root
        self.running = False
        self.remaining_time = 0
        self.after_id= None
        self.var = tk.StringVar(value="")

        self.label = tk.Label(root, text="Bitte geben Sie hier Ihre Zeit ein")
        self.label.pack()

        self.entry = tk.Entry(root, textvariable=self.var, state="normal")
        self.entry.pack()

        self.button_start = tk.Button(root, text="Start", command=self.start_countdown)
        self.button_start.pack()

        self.button_stop = tk.Button(root, text="Stop", command=self.stop_countdown)
        self.button_stop.pack()

        self.button_reset = tk.Button(root, text="Reset", command=self.reset_countdown)
        self.button_reset.pack()

    def countdown(self):
        if not self.running:
            return
        if self.remaining_time <= 0:
            self.label.config(text="Fertig!")
            self.entry.config(state="normal")
            self.button_stop.config(state="disabled")
        else:
            self.button_stop.config(state="active")
            self.label.config(text=f"Zeit: {self.remaining_time}")
            self.remaining_time=(self.remaining_time - 1)
            self.after_id = self.root.after(1000, self.countdown)

    def start_countdown(self):
        try:
            self.remaining_time = int(self.entry.get())
            self.running = True
            self.entry.config(state="readonly")
            self.countdown()
        except ValueError:
            self.label.config(text="Bitte eine gültige Zahl eingeben")

    def stop_countdown(self):
        self.running = False
        self.label.config(text=f"Timer gestoppt. Verbleibend: {self.remaining_time}")
        if self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None

    def reset_countdown(self):
        self.stop_countdown()
        self.label.config(text="Bitte geben Sie hier Ihre Zeit ein")
        self.entry.config(state="normal")
        self.var.set("")
        self.button_stop.config(state="disabled")
