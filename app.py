def add(a: float, b: float) -> float:
    """Palauta kahden luvun summa."""
    return a + b

def classify_temperature(celsius: float) -> str:
    """Luokittelee lämpötilan celsiusasteina."""
    if celsius < 0:
        return "Kylmä"
    elif 0 <= celsius < 20:
        return "Viileä"
    elif 20 <= celsius < 30:
        return "Lämmin"
    else:
        return "Kuuma"

if __name__ == "__main__":
    print(classify_temperature(21))
    
    