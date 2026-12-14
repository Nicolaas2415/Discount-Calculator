def format_rupiah(amount: float) -> str:
    return f"Rp{amount:,.0f}".replace(",", ".")

def calculate_discount(price: float, discount_percent: float) -> float:
    if price <= 0:
        raise ValueError("Price must exceed more than 0.")
    if not (0 <= discount_percent <= 100):
        raise ValueError("Discount Percentage must between 0-100.")

    discount_amount = price * (discount_percent / 100)
    return price - discount_amount

def main ():
    print("--- Discount Calculator ---")
    try:
        raw_price = input("Insert Price: ").replace(".", "")
        price = float(raw_price)
        discount = float(input("Insert discount (%): "))

        final_price = calculate_discount(price, discount)
        saved = price - final_price

        print(f"You Saved: {format_rupiah(saved)}")
        print(f"Result: {format_rupiah(final_price)}")

    except ValueError as e:
        print(f"Input is not valid: {e}")

if __name__== "__main__":
    main()
