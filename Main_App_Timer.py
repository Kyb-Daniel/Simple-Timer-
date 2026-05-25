# main.py
import tkinter as tk
from App_Timer import TimerApp

def main():
    root = tk.Tk()
    root.title("Timer")
    app = TimerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()



