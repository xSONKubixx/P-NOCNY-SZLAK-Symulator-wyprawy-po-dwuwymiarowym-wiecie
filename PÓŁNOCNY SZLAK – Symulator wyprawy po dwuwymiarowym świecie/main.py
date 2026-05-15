import random
import time

KIERUNKI = {
    "n": (0, 1),
    "s": (0, -1),
    "e": (1, 0),
    "w": (-1, 0)
}



def wpisz_tekst(komunikat, domyslnie):
    tekst = input(komunikat).strip()
    if tekst == "":
        return domyslnie
    return tekst


def wpisz_liczbe(komunikat, domyslnie, minimum=None, maksimum=None):
    tekst = input(komunikat).strip()

    if tekst == "":
        return domyslnie

    try:
        liczba = int(tekst)
    except ValueError:
        print("To nie była poprawna liczba, ustawiam:", domyslnie)
        return domyslnie

    if minimum is not None and liczba < minimum:
        print("Liczba była za mała, ustawiam:", minimum)
        return minimum

    if maksimum is not None and liczba > maksimum:
        print("Liczba była za duża, ustawiam:", maksimum)
        return maksimum

    return liczba


def odleglosc(x1, y1, x2, y2):
    return abs(x1 - x2) + abs(y1 - y2)


class Statek:
    def __init__(self, nazwa, x, y, paliwo, morale):
        self.nazwa = nazwa
        self.x = x
        self.y = y
        self.paliwo = paliwo
        self.morale = morale
        self.ladunek = 0
        self.kroki = 0
        self.odwiedzone_miejsca = []
        self.notatki = []

    def pozycja(self):
        return self.x, self.y



def stworz_swiat(rozmiar, trudnosc):
    swiat = {}

    swiat[(2, 2)] = ("latarnia", "Na horyzoncie widać starą latarnię morską.")
    swiat[(-3, 1)] = ("rafa", "Statek wpływa na płytką i niebezpieczną rafę.")
    swiat[(4, -2)] = ("wrak", "Załoga zauważa stary wrak statku.")
    swiat[(-2, -3)] = ("zatoka", "Spokojna zatoka pozwala załodze chwilę odpocząć.")
    swiat[(1, -4)] = ("prąd", "Silny prąd morski zmienia kurs statku.")

    ile_miejsc = 8 + trudnosc * 2
    typy_miejsc = ["rafa", "zatoka", "wrak", "mgła", "port", "prąd"]

    while len(swiat) < ile_miejsc:
        x = random.randint(-rozmiar, rozmiar)
        y = random.randint(-rozmiar, rozmiar)

        if (x, y) == (0, 0):
            continue

        typ = random.choice(typy_miejsc)

        if typ == "rafa":
            opis = "Pod wodą kryje się ostra rafa."
        elif typ == "zatoka":
            opis = "Mała zatoka daje chwilę bezpieczeństwa."
        elif typ == "wrak":
            opis = "Na wodzie dryfują części starego statku."
        elif typ == "mgła":
            opis = "Gęsta mgła utrudnia załodze nawigację."
        elif typ == "port":
            opis = "Niewielki port pozwala uzupełnić zapasy."
        else:
            opis = "Morski prąd niespodziewanie przesuwa statek."

        swiat[(x, y)] = (typ, opis)

    return swiat


def sprawdz_miejsce(statek, swiat, rozmiar):
    miejsce = swiat.get(statek.pozycja())

    if miejsce is None:
        print("Miejsce: zwykły akwen. Nic szczególnego się nie dzieje.")
        return

    typ, opis = miejsce
    print("Miejsce:", typ)
    print(opis)

    statek.odwiedzone_miejsca.append(typ)

    if typ == "latarnia":
        statek.morale += 8
        statek.notatki.append("Latarnia pomogła załodze odzyskać orientację.")
        print("Efekt: morale +8")

    elif typ == "rafa":
        strata = random.randint(8, 16)
        statek.paliwo -= strata
        statek.morale -= 4
        statek.notatki.append("Rafa uszkodziła kadłub i utrudniła dalszy rejs.")
        print("Efekt: paliwo -", strata)
        print("Efekt: morale -4")

    elif typ == "wrak":
        znaleziono = random.randint(1, 3)
        paliwo = random.randint(5, 14)
        statek.ladunek += znaleziono
        statek.paliwo += paliwo
        statek.notatki.append("Z wraku udało się zabrać przydatne części.")
        print("Efekt: ładunek +", znaleziono)
        print("Efekt: paliwo +", paliwo)

    elif typ == "zatoka":
        odpoczynek = random.randint(5, 12)
        statek.morale += odpoczynek
        statek.notatki.append("Postój w zatoce poprawił nastroje załogi.")
        print("Efekt: morale +", odpoczynek)

    elif typ == "mgła":
        statek.morale -= 5
        przesuniecie = random.choice(list(KIERUNKI.values()))
        stara_pozycja = statek.pozycja()
        statek.x += przesuniecie[0]
        statek.y += przesuniecie[1]
        statek.notatki.append("Mgła zmyliła załogę i statek zboczył z kursu.")
        print("Efekt: morale -5")
        print("Efekt: pozycja", stara_pozycja, "->", statek.pozycja())

    elif typ == "port":
        paliwo = random.randint(10, 20)
        statek.paliwo += paliwo
        statek.morale += 3
        statek.notatki.append("W porcie uzupełniono część zapasów.")
        print("Efekt: paliwo +", paliwo)
        print("Efekt: morale +3")

    elif typ == "prąd":
        stara_pozycja = statek.pozycja()
        statek.x += random.randint(-2, 2)
        statek.y += random.randint(-2, 2)
        statek.notatki.append("Silny prąd przesunął statek w inne miejsce.")
        print("Efekt: pozycja", stara_pozycja, "->", statek.pozycja())

    statek.x = max(-rozmiar - 2, min(rozmiar + 2, statek.x))
    statek.y = max(-rozmiar - 2, min(rozmiar + 2, statek.y))


def zdarzenie_losowe(statek, trudnosc):
    los = random.randint(1, 100)

    if los <= 15 + trudnosc * 3:
        strata = random.randint(6, 12 + trudnosc * 2)
        statek.paliwo -= strata
        statek.morale -= 2
        statek.notatki.append("Sztorm zabrał część paliwa i spowolnił wyprawę.")
        print("Zdarzenie losowe: sztorm")
        print("Efekt: paliwo -", strata)
        print("Efekt: morale -2")

    elif los <= 28 + trudnosc * 2:
        zysk = random.randint(5, 15)
        statek.paliwo += zysk
        statek.notatki.append("Załoga znalazła dryfujące beczki z paliwem.")
        print("Zdarzenie losowe: dryfujące zapasy")
        print("Efekt: paliwo +", zysk)

    elif los <= 38:
        statek.ladunek += 1
        statek.morale += 2
        statek.notatki.append("Odnaleziono ciekawy okaz do badań.")
        print("Zdarzenie losowe: znalezisko badawcze")
        print("Efekt: ładunek +1")
        print("Efekt: morale +2")

    elif los <= 48:
        strata = random.randint(3, 8)
        statek.morale -= strata
        statek.notatki.append("Załoga pokłóciła się o dalszy kierunek rejsu.")
        print("Zdarzenie losowe: kłótnia załogi")
        print("Efekt: morale -", strata)

    else:
        print("Zdarzenie losowe: spokojny rejs.")


def wybierz_ruch_auto(statek, cel_x, cel_y):
    
    if random.randint(1, 100) <= 15:
        return random.choice(list(KIERUNKI.keys()))

    roznica_x = cel_x - statek.x
    roznica_y = cel_y - statek.y

    if abs(roznica_x) >= abs(roznica_y) and roznica_x != 0:
        if roznica_x > 0:
            return "e"
        return "w"

    if roznica_y != 0:
        if roznica_y > 0:
            return "n"
        return "s"

    return random.choice(list(KIERUNKI.keys()))


def pokaz_start(statek, rozmiar, cel_x, cel_y, paliwo_startowe, trudnosc, tryb):
    print("\n" + "=" * 55)
    print("START WYPRAWY: PÓŁNOCNY SZLAK")
    print("=" * 55)
    print("Nazwa statku:", statek.nazwa)
    print("Pozycja startowa:", statek.pozycja())
    print("Paliwo startowe:", paliwo_startowe)
    print("Morale startowe:", statek.morale)
    print("Granice świata: od", -rozmiar, "do", rozmiar, "na obu osiach")
    print("Cel wyprawy:", (cel_x, cel_y))
    print("Poziom trudności:", trudnosc)
    print("Tryb:", tryb)
    print("Wyprawa kończy się po dotarciu do celu, utracie paliwa lub morale, wyjściu poza mapę albo po limicie kroków.")
    print("=" * 55)


def pobierz_kierunek(statek, cel_x, cel_y, tryb):
    if tryb == "auto":
        kierunek = wybierz_ruch_auto(statek, cel_x, cel_y)
        print("Autopilot wybrał kierunek:", kierunek)
        return kierunek

    kierunek = input("Kierunek [n/s/e/w], Enter = autopilot, q = koniec: ").lower().strip()

    if kierunek == "":
        kierunek = wybierz_ruch_auto(statek, cel_x, cel_y)
        print("Wybrano autopilota. Kierunek:", kierunek)

    return kierunek


def wykonaj_krok(statek, swiat, rozmiar, cel_x, cel_y, tryb, trudnosc):
    print("\nKROK", statek.kroki + 1)
    print("-" * 55)

    pozycja_przed = statek.pozycja()
    paliwo_przed = statek.paliwo
    morale_przed = statek.morale

    print("Pozycja przed ruchem:", pozycja_przed)
    print("Paliwo:", paliwo_przed)
    print("Morale:", morale_przed)
    print("Odległość od celu:", odleglosc(statek.x, statek.y, cel_x, cel_y))

    kierunek = pobierz_kierunek(statek, cel_x, cel_y, tryb)

    if kierunek == "q":
        return "Ręczne zakończenie wyprawy"

    if kierunek not in KIERUNKI:
        print("Niepoprawny kierunek. Statek traci trochę paliwa na poprawienie kursu.")
        statek.paliwo -= 1
        statek.kroki += 1
        return None

    dx, dy = KIERUNKI[kierunek]
    statek.x += dx
    statek.y += dy

    koszt_ruchu = 4 + trudnosc
    statek.paliwo -= koszt_ruchu
    statek.kroki += 1

    print("Ruch:", kierunek)
    print("Pozycja po ruchu:", statek.pozycja())
    print("Koszt ruchu:", koszt_ruchu)

    sprawdz_miejsce(statek, swiat, rozmiar)
    zdarzenie_losowe(statek, trudnosc)

    print("\nStan po kroku:")
    print("Pozycja:", statek.pozycja())
    print("Paliwo:", paliwo_przed, "->", statek.paliwo)
    print("Morale:", morale_przed, "->", statek.morale)
    print("Ładunek badawczy:", statek.ladunek)

    return None


def sprawdz_koniec(statek, rozmiar, cel_x, cel_y, limit_krokow):
    if statek.x == cel_x and statek.y == cel_y:
        return "Dotarto do celu"

    if statek.paliwo <= 0:
        return "Skończyło się paliwo"

    if statek.morale <= 0:
        return "Załoga straciła morale"

    if statek.kroki >= limit_krokow:
        return "Osiągnięto limit kroków"

    if statek.x < -rozmiar or statek.x > rozmiar or statek.y < -rozmiar or statek.y > rozmiar:
        return "Statek opuścił bezpieczny obszar mapy"

    return None


def policz_wynik(statek, cel_x, cel_y, powod):
    wynik = 0
    wynik += max(0, statek.paliwo)
    wynik += max(0, statek.morale)
    wynik += statek.ladunek * 25
    wynik -= statek.kroki * 2
    wynik -= odleglosc(statek.x, statek.y, cel_x, cel_y) * 5

    if powod == "Dotarto do celu":
        wynik += 120

    return wynik


def pokaz_raport(statek, start_x, start_y, paliwo_startowe, morale_startowe, rozmiar, cel_x, cel_y, trudnosc, powod):
    wynik = policz_wynik(statek, cel_x, cel_y, powod)

    print("\n" + "=" * 55)
    print("RAPORT KOŃCOWY")
    print("=" * 55)

    print("Statek:", statek.nazwa)
    print("Pozycja startowa:", (start_x, start_y))
    print("Paliwo startowe:", paliwo_startowe)
    print("Morale startowe:", morale_startowe)
    print("Rozmiar świata:", rozmiar)
    print("Poziom trudności:", trudnosc)

    print("\nCel:", (cel_x, cel_y))
    print("Pozycja końcowa:", statek.pozycja())
    print("Liczba kroków:", statek.kroki)
    print("Pozostałe paliwo:", statek.paliwo)
    print("Morale końcowe:", statek.morale)
    print("Ładunek badawczy:", statek.ladunek)
    print("Powód zakończenia:", powod)

    print("\nOdwiedzone miejsca:")
    if statek.odwiedzone_miejsca:
        for miejsce in statek.odwiedzone_miejsca:
            print("-", miejsce)
    else:
        print("- brak")

    print("\nNotatki z wyprawy:")
    if statek.notatki:
        for notatka in statek.notatki[-10:]:
            print("-", notatka)
    else:
        print("- brak większych zdarzeń")

    print("\nWynik końcowy:", wynik)

    if powod == "Dotarto do celu" and wynik >= 120:
        print("Ocena: pełny sukces")
    elif wynik >= 80:
        print("Ocena: dobry wynik")
    elif wynik >= 30:
        print("Ocena: częściowy sukces")
    else:
        print("Ocena: wyprawa nieudana")

    print("=" * 55)


def uruchom_symulacje():
    print("\nSymulator wyprawy: PÓŁNOCNY SZLAK")
    print("Sterujesz statkiem badawczym płynącym przez dwuwymiarowy świat.")
    print("Mapa jest opisana współrzędnymi x oraz y.\n")

    nazwa = wpisz_tekst("Nazwa statku [Aurora]: ", "Aurora")
    start_x = wpisz_liczbe("Start X [-5 do 5, domyślnie 0]: ", 0, -5, 5)
    start_y = wpisz_liczbe("Start Y [-5 do 5, domyślnie 0]: ", 0, -5, 5)
    paliwo = wpisz_liczbe("Paliwo startowe [50-200, domyślnie 120]: ", 120, 50, 200)
    morale = wpisz_liczbe("Morale załogi [20-100, domyślnie 70]: ", 70, 20, 100)
    rozmiar = wpisz_liczbe("Rozmiar świata [8-20, domyślnie 12]: ", 12, 8, 20)
    trudnosc = wpisz_liczbe("Poziom trudności [1-3, domyślnie 2]: ", 2, 1, 3)
    limit_krokow = wpisz_liczbe("Limit kroków [20-80, domyślnie 45]: ", 45, 20, 80)

    tryb = wpisz_tekst("Tryb: reczny / auto [auto]: ", "auto").lower()
    if tryb not in ["reczny", "auto"]:
        print("Nieprawidłowy tryb, ustawiono auto.")
        tryb = "auto"

    cel_x = random.randint(-rozmiar, rozmiar)
    cel_y = random.randint(-rozmiar, rozmiar)

    while cel_x == start_x and cel_y == start_y:
        cel_x = random.randint(-rozmiar, rozmiar)
        cel_y = random.randint(-rozmiar, rozmiar)

    statek = Statek(nazwa, start_x, start_y, paliwo, morale)
    swiat = stworz_swiat(rozmiar, trudnosc)

    pokaz_start(statek, rozmiar, cel_x, cel_y, paliwo, trudnosc, tryb)

    if tryb == "reczny":
        print("\nW trybie ręcznym wpisuj n/s/e/w.")
        print("Enter uruchamia autopilota, a q kończy wyprawę wcześniej.")

    input("\nNaciśnij Enter, żeby rozpocząć wyprawę...")

    powod = None

    while powod is None:
        powod_reczny = wykonaj_krok(statek, swiat, rozmiar, cel_x, cel_y, tryb, trudnosc)

        if powod_reczny is not None:
            powod = powod_reczny
        else:
            powod = sprawdz_koniec(statek, rozmiar, cel_x, cel_y, limit_krokow)

        time.sleep(0.2)

    pokaz_raport(statek, start_x, start_y, paliwo, morale, rozmiar, cel_x, cel_y, trudnosc, powod)


def main():
    while True:
        uruchom_symulacje()
        jeszcze_raz = input("\nUruchomić nową wyprawę? [t/n]: ").lower().strip()

        if jeszcze_raz != "t":
            print("Koniec programu.")
            break


if __name__ == "__main__":
    main()
