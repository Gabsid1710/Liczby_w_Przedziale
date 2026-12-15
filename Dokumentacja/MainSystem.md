# Projekt 09: Liczby w przedziale (C++ / C#)

Dwie równoważne implementacje tego samego algorytmu wraz z automatycznym benchmarkiem:

| Język | Plik źródłowy | Standard / platforma | Plik wynikowy |
|-------|---------------|----------------------|---------------|
| C++   | `range_filter.cpp` | ISO C++20 | `times_cpp.csv` |
| C#    | `Program.cs`       | .NET (net10.0) | `times_cs.csv` |

Programy uruchamiaj w konfiguracji **Release**. Czasy z Debug nie nadają się do porównania.

## Co robią programy

Z rekordów `(ID, value)` wybierają ID tych rekordów, których `value` mieści się w przedziale `[lo, hi]` (obie granice należą do przedziału).

Algorytm (jawna pętla, bez gotowych funkcji bibliotecznych):

1. Jeśli `lo > hi`, przedział jest błędny i zostaje odrzucony.
2. Dla każdego rekordu sprawdzany jest warunek `value >= lo && value <= hi`.
3. Jeśli jest spełniony, `ID` trafia na koniec listy wynikowej.
4. Wynik zachowuje kolejność wejściową. Puste wejście lub brak trafień dają pustą listę.

Przykład: rekordy `[(10, 2), (20, 5), (30, 8)]`, przedział `2..5`, wynik `[10, 20]`.

## Skąd pochodzą dane

Dane generuje osobny program (C++20, `std::mt19937` ze stałym ziarnem, więc są powtarzalne). Trzy pliki zawierają po 12 zestawów każdy:

```
data/
├── data_1000.txt
├── data_10000.txt
├── data_100000.txt
└── manifest.txt      (nazwa pliku;fingerprint, pomijany przez programy)
```

Format pliku: każdy zestaw zaczyna się nagłówkiem, po którym idą rekordy `id,value`:

```
# Dataset: None_Boundary
957,-8532
161,-4654
...
```

Nazwa zestawu ma postać `Proporcja_Przedział`:

- **Proporcja trafień:** `None` (0%), `Low` (1%), `Half` (50%), `All` (100%)
- **Przedział** (granice przypisywane na podstawie nazwy):

| Przedział | lo | hi |
|-----------|----|----|
| `Boundary` | 1 | 100 |
| `Negative` | -100 | -1 |
| `Single` | 5 | 5 |

Łącznie 3 rozmiary × 4 proporcje × 3 przedziały = 36 wariantów.

## Jak wczytywane są dane

- Program skanuje katalog z danymi i bierze wszystkie pliki `.txt` poza `manifest.txt`.
- Każdy plik jest wczytywany w całości do pamięci **przed** pomiarem. Wczytywanie nie wchodzi do mierzonego czasu.
- Błędne linie są pomijane (C++ wypisuje ostrzeżenie).
- Nieznane nazwy przedziałów są pomijane z komunikatem.

### Gdzie umieścić folder `data`

| Program | Domyślna lokalizacja `data` |
|---------|-----------------------------|
| C++ (Visual Studio) | folder projektu, obok `.vcxproj` |
| C# (Visual Studio) | `bin\Release\net10.0\data`, najwygodniej skopiować automatycznie wpisem w `.csproj`: |

```xml
<ItemGroup>
  <None Include="data\**\*.txt" CopyToOutputDirectory="PreserveNewest" />
</ItemGroup>
```

Można też podać własną ścieżkę jako pierwszy argument.

## Uruchomienie

Argumenty (wszystkie opcjonalne): `<katalog_danych> <liczba_powtórzeń> <plik_csv>`

```bash
# C++ (po kompilacji w Release)
Liczby_w_Przedziale.exe data 200 times_cpp.csv

# C#
dotnet run -c Release -- data 200 times_cs.csv
```

Domyślnie: katalog `data`, 200 powtórzeń.

## Sposób pomiaru

- Mierzony jest tylko algorytm razem z utworzeniem wyniku (nowa lista na każdą próbę).
- Zegary: `std::chrono::steady_clock` (C++) i `Stopwatch.GetTimestamp` (C#), wynik w **nanosekundach**.
- C# wykonuje przed pomiarem **50 niemierzonych wywołań** (rozgrzewka) w tym samym procesie.
- Po każdej próbie wynik jest sprawdzany **poza pomiarem** niezależną pętlą. Błędna próba jest odrzucana, a ich liczba trafia na standardowe wyjście błędów.

## Gdzie są wyniki

Wyniki trafiają do pliku CSV w **katalogu roboczym** programu (lub pod ścieżką podaną trzecim argumentem):

- C++: `times_cpp.csv`. W Visual Studio jest to folder projektu.
- C#: `times_cs.csv`. W Visual Studio jest to `bin\Release\net10.0`.

Format (jeden wiersz = jedna zaakceptowana próba):

```
lang,size,dataset,rep,time_ns,result_count
cpp,1000,None_Boundary,0,1200,0
```

| Kolumna | Znaczenie |
|---------|-----------|
| `lang` | `cpp` lub `cs` |
| `size` | liczba rekordów w zestawie |
| `dataset` | nazwa zestawu, np. `Half_Negative` |
| `rep` | numer powtórzenia |
| `time_ns` | czas algorytmu w nanosekundach |
| `result_count` | liczba ID w wyniku |

Pliki z obu języków mają identyczny układ kolumn, więc można je bezpośrednio połączyć do porównania median i rozrzutu.
