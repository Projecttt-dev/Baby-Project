import tkinter as tk

# Create main window
root = tk.Tk()
root.title("My First Tkinter App")

# Add a label
label = tk.Label(root, text="Hello, World!")
label.pack()

# Run the application
root.mainloop()
