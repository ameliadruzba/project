def rysuj_choinke(wysokosc: int):
    """Rysuje choinkę o zadanej wysokości."""
    if wysokosc < 1:
        print("Wysokość musi być większa od zera!")
        return

    for i in range(wysokosc):
        print(" " * (wysokosc - i - 1) + "*" * (2 * i + 1))

    # Pień choinki
    print(" " * (wysokosc - 1) + "|")

if __name__ == "__main__":
    try:
        wysokosc = int(input("Podaj wysokość choinki: "))
        rysuj_choinke(wysokosc)
    except ValueError:
        print("Podaj poprawną liczbę!")