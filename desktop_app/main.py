import tkinter as tk

def main():
    # Create the main window
    root = tk.Tk()
    root.title("Social Life App - Desktop")
    root.geometry("800x600")

    # Add a label
    label = tk.Label(root, text="Application Main Window")
    label.pack(pady=20)

    # Start the application event loop
    root.mainloop()

if __name__ == "__main__":
    main()