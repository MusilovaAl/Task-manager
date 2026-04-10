class Ukol:
    def __init__(self, cislo_ukolu, nazev, popis):
        self.cislo_ukolu = cislo_ukolu
        self.nazev = nazev
        self.popis = popis

    def __str__(self):
        return f"Úkol {self.cislo_ukolu}: {self.nazev} - {self.popis}"

class SpravceUkolu:
    def __init__(self):
        self.ukoly = []
        self.dalsi_cislo_ukolu = 1

    def pridat_ukol(self, nazev, popis):
        if not nazev.strip():
            print("Název úkolu nemůže být prázdný.")
            return
        if not popis.strip():
            print("Popis úkolu nemůže být prázdný.")
            return
        ukol = Ukol(self.dalsi_cislo_ukolu, nazev, popis)
        self.ukoly.append(ukol)
        self.dalsi_cislo_ukolu += 1
        print(f"Úkol '{nazev}' byl přidán.")

    def zobrazit_ukoly(self):
        if not self.ukoly:
            print("Žádné úkoly nejsou k dispozici.")
            return
        for ukol in self.ukoly:
            print(ukol)

    def odstranit_ukol(self, cislo_ukolu):
        for ukol in self.ukoly:
            if ukol.cislo_ukolu == cislo_ukolu:
                self.ukoly.remove(ukol)
                print(f"Úkol '{ukol.nazev}' byl odstraněn.")
                return
        print(f"Žádný úkol s číslem {cislo_ukolu} nebyl nalezen.")

    def hlavni_menu(self):
        print("Správce úkolů - Hlavní menu")
        print("1. Přidat nový úkol")
        print("2. Zobrazit všechny úkoly")
        print("3. Odstranit úkol")
        print("4. Konec programu")
        volba = input("Vyberte možnost (1-4): ")
        return volba

def main():
    spravce_ukolu = SpravceUkolu()
    while True:
        volba = spravce_ukolu.hlavni_menu()
        try:
            volba = int(volba)
        except ValueError:
            print("Prosím zadejte platné číslo. Zkuste to znovu.")
            continue
        if volba == 1:
            attempts = 0
            while attempts < 2:
                nazev = input("Zadejte název úkolu: ")
                popis = input("Zadejte popis úkolu: ")
                if not nazev.strip() or not popis.strip():
                    print("Název a popis úkolu nemohou být prázdné.")
                    attempts += 1
                else:
                    spravce_ukolu.pridat_ukol(nazev, popis)
                    break
            else:
                print("Příliš mnoho pokusů. Zpět do hlavního menu.")
        elif volba == 2:
            spravce_ukolu.zobrazit_ukoly()
        elif volba == 3:
            while True:
                cislo_ukolu = input("Zadejte číslo úkolu k odstranění: ")
                try:
                    cislo_ukolu = int(cislo_ukolu)
                    spravce_ukolu.odstranit_ukol(cislo_ukolu)
                    break
                except ValueError:
                    print("Prosím zadejte platné číslo úkolu.")
        elif volba == 4:
            print("Konec programu.")
            break
        else:
            print("Neplatná možnost, vyberte znovu.")

if __name__ == "__main__":
    main()