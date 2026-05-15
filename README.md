# Symulator wyprawy po dwuwymiarowym świecie


## Temat

Tekstowy symulator wyprawy statku badawczego przez nieznany morski obszar.

Program działa w terminalu. Pokazuje początek wyprawy, wpisane ustawienia,
kolejne kroki, pozycję `x/y`, paliwo, morale, zdarzenia losowe,
specjalne miejsca na mapie oraz raport końcowy.

## Uruchomienie

Wymagany Python 3.

```bash
python main.py
```

Nie trzeba instalować żadnych bibliotek.

## Sterowanie

Najwygodniej wybrać tryb `auto`, wtedy program sam wykonuje ruchy.

W trybie ręcznym:

- `n` - północ
- `s` - południe
- `e` - wschód
- `w` - zachód
- Enter - autopilot na jeden ruch
- `q` - zakończenie wyprawy

## Zawartość

Program zawiera:

- świat 2D z granicami,
- zasoby: paliwo i morale,
- kilka typów elementów świata,
- zdarzenia losowe wpływające na wyprawę,
- limit kroków,
- różne warunki zakończenia,
- raport końcowy,
- możliwość uruchomienia kolejnej symulacji.
