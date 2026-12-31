def add_tax(price: float) -> float:
    return price * 1.18

if __name__ == "__main__":
    print("Testing:", add_tax(100))