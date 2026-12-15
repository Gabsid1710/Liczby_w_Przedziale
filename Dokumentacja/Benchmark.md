# Benchmark: jedno polecenie dla całego pipeline'u

```
python benchmark.py
```

Uruchamiaj z głównego folderu repozytorium (tam, gdzie leży `benchmark.py`). Opcje: `--reps N` (powtórzenia pomiaru na zestaw, domyślnie 200), `--skip-tests` (tylko do szybkich prób, to nie jest pomiar oficjalny).

## Wymagania

- Python 3 z `matplotlib` (`python -m pip install -r requirements.txt`)
- .NET SDK 10 (`dotnet`)
- Visual Studio z obciążeniem „Programowanie aplikacji klasycznych w C++" (MSBuild, toolset v145). Bez MSBuild skrypt użyje `g++`/`clang++`, ale wtedy czasy C++ nie są porównywalne z pomiarem z Visual Studio.

## Kroki (pierwszy błąd zatrzymuje wszystko)

| # | Krok | Co jest sprawdzane |
|---|------|--------------------|
| 1 | Środowisko | narzędzia, wersje, sprzęt → `Results/benchmark_environment.json` |
| 2 | Walidacja danych | `validate_data.py`, wymagany `verification_status = PASS` (SHA-256 i fingerprint) |
| 3 | Kompilacja C++ | Release x64 (program i projekt testów) |
| 4 | Testy C++ | wszystkie testy zaliczone |
| 5 | Testy C# | `dotnet test` w Release, brak niezaliczonych |
| 6 | Kompilacja C# | Release |
| 7 | Pomiar C++ | zapis `Results/times_cpp.csv` |
| 8 | Pomiar C# | zapis `Results/times_cs.csv` |
| 9 | Kontrola wyników | struktura CSV, liczba powtórzeń, rozmiary i `result_count` każdego zestawu porównane z **niezależnym obliczeniem w Pythonie** wprost z plików `Data/` |
| 10 | Analiza | `DataAnalyzer/main.py` → **`Raport.md`** (+ folder `images/`) w głównym folderze repo |

Stare pliki CSV są usuwane przed pomiarem, a poprzedni `Raport.md` jest zastępowany tylko wtedy, gdy analiza się powiedzie.

## Wyniki

- `Raport.md` i `images/`: raport końcowy
- `Results/times_cpp.csv`, `Results/times_cs.csv`: surowe czasy (ns)
- `Results/integrity_results.json`: wynik walidacji danych
- `Results/benchmark_run.log`: pełny log uruchomienia
- `Results/benchmark_environment.json`: system, CPU, RAM, wersje Pythona, .NET, kompilatora

Na czas pomiaru (kroki 7 i 8) zamknij inne ciężkie programy, żeby nie zakłócać czasów.

## Końce linii i SHA-256

Sumy SHA-256 w `environment_manifest.json` są policzone dla plików z końcami linii **CRLF**. Plik `.gitattributes` w repo wymusza CRLF dla `Data/*.txt` i `experiment_config.json`, dzięki czemu walidacja przechodzi też po pobraniu repo jako ZIP z GitHuba albo na Linuksie/macOS. Fingerprint danych nie zależy od końców linii.
