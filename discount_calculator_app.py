import tkinter as tk
from tkinter import messagebox

def format_rupiah(amount: float) -> str:
    return f"Rp{amount:,.0f}".replace(",", ".")

def calculate_discount(price: float, discount_percent: float) -> float:
    if price <= 0:
        raise ValueError("Price must exceed more than 0.")
    if not (0 <= discount_percent <= 100):
        raise ValueError("Discount Percentage must between 0-100.")

    discount_amount = price * (discount_percent / 100)
    return price - discount_amount

def on_calculate ():
    try:
        raw_price = entry_price.get().replace(".", "")
        price = float(raw_price)
        discount = float(entry_discount.get())

        final_price = calculate_discount(price, discount)
        label_result.config(text=f"Result: {format_rupiah(final_price)}", fg="blue")
    except ValueError as e:
        messagebox.showerror("Invalid Input", str(e))


window = tk.Tk()
window.title("Discount Calculator")
window.geometry("320x230")
window.config(padx=20, pady=20)

tk.Label(window, text="Original Price (Rp):").pack(anchor="w")
entry_price = tk.Entry(window, width=30)
entry_price.pack(pady=(0, 10))

tk.Label(window, text="Discount (%):").pack(anchor="w")
entry_discount = tk.Entry(window, width=30)
entry_discount.pack(pady=(0, 15))


tk.Button(window, text="Calculate", command=on_calculate, bg="#4CAF50", fg="white").pack(fill="x")

label_result = tk.Label(window, text="Result: Rp0", font=("Arial", 12, "bold"))
label_result.pack(pady=15)

window.mainloop()
