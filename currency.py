import tkinter as tk
from tkinter import ttk, messagebox

# Exchange rates relative to INR
rates = {
    "INR": 1,
    "USD": 95.7,
    "EUR": 111.0,
    "GBP": 128.5,
    "AED": 26.1,
    "JPY": 0.65
}


def convert():
    try:
        amount = float(amount_entry.get())

        # Get selected currencies
        source = from_box.get()
        target = to_box.get()

        # Convert source currency to INR
        amount_in_inr = amount * rates[source]

        # Convert INR to target currency
        result = amount_in_inr / rates[target]

        # Display result
        result_label.config(
            text=f"{amount:.2f} {source} = {result:.2f} {target}"
        )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter a valid amount"
        )


# ---------------- WINDOW ----------------

root = tk.Tk()
root.title("Currency Converter")
root.geometry("450x450")
root.resizable(False, False)
root.configure(bg="#f2f5f9")


# ---------------- TITLE ----------------

title = tk.Label(
    root,
    text="💱 Currency Converter",
    font=("Arial", 24, "bold"),
    bg="#f2f5f9",
    fg="#222222"
)

title.pack(pady=30)


# ---------------- AMOUNT ----------------

tk.Label(
    root,
    text="Enter Amount",
    font=("Arial", 12),
    bg="#f2f5f9"
).pack()

amount_entry = tk.Entry(
    root,
    font=("Arial", 15),
    width=25,
    justify="center"
)

amount_entry.pack(pady=10)


# ---------------- FROM CURRENCY ----------------

tk.Label(
    root,
    text="From Currency",
    font=("Arial", 12),
    bg="#f2f5f9"
).pack()

from_box = ttk.Combobox(
    root,
    values=list(rates.keys()),
    state="readonly",
    width=22,
    font=("Arial", 12)
)

from_box.pack(pady=10)
from_box.set("USD")


# ---------------- TO CURRENCY ----------------

tk.Label(
    root,
    text="To Currency",
    font=("Arial", 12),
    bg="#f2f5f9"
).pack()

to_box = ttk.Combobox(
    root,
    values=list(rates.keys()),
    state="readonly",
    width=22,
    font=("Arial", 12)
)

to_box.pack(pady=10)
to_box.set("INR")


# ---------------- CONVERT BUTTON ----------------

convert_button = tk.Button(
    root,
    text="CONVERT",
    command=convert,
    font=("Arial", 12, "bold"),
    bg="#2563eb",
    fg="white",
    padx=30,
    pady=8,
    cursor="hand2"
)

convert_button.pack(pady=20)


# ---------------- RESULT ----------------

result_label = tk.Label(
    root,
    text="Result will appear here",
    font=("Arial", 16, "bold"),
    bg="#f2f5f9",
    fg="green"
)

result_label.pack(pady=10)


root.mainloop()