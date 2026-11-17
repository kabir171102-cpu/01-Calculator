
import tkinter as tk

# Create main window
root = tk.Tk()

# Set window title
root.title("Kabir's Calculator")

# Set window size
root.geometry("350x450")

# Set background color
root.configure(bg="#2F2C2C")

# Create display screen
display = tk.Entry(
    root,
    font=("Arial", 24),
    bg="#333333",
    fg="white",
    justify="right",
    bd=0
)

# Display screen position
display.pack(
    padx=20,
    pady=30,
    fill="x",
    ipady=15
)


# Create a separate frame for buttons
button_frame = tk.Frame(root, bg="#2F2C2C")
button_frame.pack()

buttons = ["7", "8", "9",
           "4", "5", "6",
           "1", "2", "3",
           "0"]

for index, number in enumerate(buttons):

    button = tk.Button(
        button_frame,
        text=number,
        font=("Arial", 18),
        bg="#444444",
        fg="white",
        width=5,
        height=2
    )

    if number == "0":
        button.grid(row=3, column=1, padx=5, pady=5)
    else:
        row = index // 3
        column = index % 3

        button.grid(
            row=row,
            column=column,
            padx=5,
            pady=5
        )
