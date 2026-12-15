# Testy (C++ i C#)

Testy są dodane do obu rozwiązań, osobno dla każdego języka. Podział: jednostkowe, integracyjne, negatywne.

## C++ (`Liczby_w_Przedziale/Liczby_w_Przedziale.slnx`)

1. Otwórz rozwiązanie. Pojawił się w nim projekt `Liczby_w_Przedziale_Testy` (39 testów).
2. Prawy klik na `Liczby_w_Przedziale_Testy` → **Ustaw jako projekt startowy** → **Ctrl+F5**.
3. Oczekiwany wynik na końcu: `Wynik: 39 zaliczonych, 0 niezaliczonych`.
4. Opcjonalnie argument filtruje testy: `Unit`, `Integration`, `Negative`.

Test dołącza `Liczby_w_Przedziale.cpp` bezpośrednio (z `main` zmienionym na `benchmark_main`), więc kod programu nie jest modyfikowany. Przed pomiarami ustaw z powrotem `Liczby_w_Przedziale` jako projekt startowy.

## C# (`Liczby_w_przedziale_c#/Liczby_w_przedziale_c#.slnx`)

1. Otwórz rozwiązanie. Pojawił się w nim projekt `Liczby_w_przedziale_cs.Tests` (xUnit).
2. **Test → Uruchom wszystkie testy** albo w folderze rozwiązania: `dotnet test`.
3. Filtry: `dotnet test --filter Category=Unit` (także `Integration`, `Negative`).

Zmiany w programie C#, potrzebne tylko do testów: słowo `internal` przed `FilterRange`, `Load`, `IntervalFor`, `Main` w `Program.cs` oraz wpis `InternalsVisibleTo` w `.csproj`. Działanie programu bez zmian.

## Testy nie potrzebują folderu `Data`
Tworzą własne tymczasowe katalogi i same je usuwają.
