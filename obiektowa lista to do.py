class ToDo:
    def __init__(self, *args):
        self.produkty = list(args)  # Lista produktów
        self.wykonane = []  # Lista ukończonych

    @property
    def lista(self):
        """Zwraca listę zadań jako tekst."""
        return "\n".join(
            f"{produkt} = {'DONE ✅' if produkt in self.wykonane else 'XXXXX ❌'}"
            for produkt in self.produkty
        )

    def done(self, *prod):
        """Oznacza produkty jako wykonane."""
        for produkt in prod:
            if produkt in self.produkty and produkt not in self.wykonane:
                self.wykonane.append(produkt)

    @lista.deleter
    def lista(self):
        """Usuwa wszystkie produkty z listy."""
        print("🗑️ Usuwam wszystkie zadania!")
        self.produkty.clear()
        self.wykonane.clear()


# 📌 Testowanie klasy
instancja = ToDo('majonez', 'pomidory', 'ogórek')

print(instancja.lista)  # Wyświetla listę
print('...............')

instancja.done('majonez')  # Oznaczamy "majonez" jako DONE
print(instancja.lista)  # Sprawdzenie statusu

print('...............')
del instancja.lista  # Usuwamy wszystkie produkty
print(instancja.lista)  # Powinna być pusta
