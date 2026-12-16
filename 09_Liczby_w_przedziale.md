# Projekt 09: Liczby w przedziale

**Języki:** C++ / C#

## Zadanie

Z rekordów `ID`, `value` wczytanych z pliku wybierzcie ID tych, których całkowite `value` mieści się w podanym przedziale. Dolna i górna granica należą do przedziału. Przed rozpoczęciem sprawdźcie, czy dolna granica nie jest większa od górnej; taki błędny przedział odrzućcie.

### Jak działa algorytm

1. Utwórzcie pustą listę wynikową i zacznijcie od pierwszego rekordu.
2. Sprawdźcie dwa warunki: wartość jest większa lub równa dolnej granicy oraz mniejsza lub równa górnej. Połączcie je logicznym „i”. Oba muszą być prawdziwe.
3. Jeśli warunki są spełnione, dopiszcie ID na koniec listy. W przeciwnym razie pomińcie rekord.
4. Sprawdźcie w ten sposób wszystkie rekordy i zwróćcie listę w kolejności wejściowej. Puste wejście lub brak trafień dają pustą listę.

### Przykład krok po kroku

Rekordy `(ID, value)`: `[(10, 2), (20, 5), (30, 8)]`. Przedział: od `2` do `5`.

1. `value = 2`: spełnia obie nierówności, więc wynik to `[10]`.
2. `value = 5`: również pasuje, więc wynik to `[10, 20]`.
3. `value = 8`: przekracza górną granicę, więc lista się nie zmienia.

Wynikiem jest `[10, 20]`, a nie lista wartości `[2, 5]`. Gdy obie granice są równe, szukacie dokładnie tej jednej wartości.

## Dane i przypadki testowe

Przedziały obejmujące zero, mało, połowę i wszystkie rekordy. Sprawdźcie wartości na granicach, liczby ujemne i przedział jednoelementowy.

## Benchmark

- Zaimplementujcie opisany algorytm w obu językach, bez zastępowania go gotową funkcją biblioteczną. Porównajcie czas dla co najmniej trzech różnych liczb elementów i wymienionych wariantów, używając tych samych danych.
- Skrypt ma automatycznie uruchamiać wielokrotne próby i zapisywać czasy do CSV. Mierzcie sam algorytm wraz z utworzeniem wyniku, bez wczytywania danych i zapisu plików. Sprawdzajcie wynik poza pomiarem; odrzucajcie błędne próby.
- W C# przed pomiarem wykonajcie niemierzone wywołania algorytmu w tym samym procesie (rozgrzewkę).
- Porównajcie mediany i rozrzut czasów; podajcie jednostki oraz liczbę powtórzeń.

## Definition of Done — co dostarczacie

- [ ] Kod obu implementacji i automatycznego benchmarku oraz krótką instrukcję uruchomienia.
- [ ] Dane lub generator pozwalający je odtworzyć, testy z oczekiwanymi wynikami i surowe czasy w CSV.
- [ ] Raport MD: metoda pomiaru, sprzęt i wersje narzędzi, wyniki, wykresy i wnioski. Obrazy w podkatalogu, połączone ścieżkami względnymi.
- [ ] Zgodny z MD, profesjonalnie złożony PDF przez Pandoc, bez uciętej treści i artefaktów wydruku z przeglądarki, wraz z poleceniem eksportu. **Jakość PDF jest jednym z kryteriów dobrej oceny.**
