# Instrukcja: jak uruchomić benchmark (krok po kroku)

Ta instrukcja zakłada, że **nic nie wiesz** o tym projekcie. Wystarczy przejść ją od góry do dołu.

**Co się stanie na końcu?** Program sam sprawdzi dane, przetestuje oba programy (C++ i C#), zmierzy ich czas, a potem zrobi gotowy raport w pliku **`Raport.md`**. Ty klikasz jeden plik.

---

## Część 1. Instalacja (robisz to tylko raz na komputerze)

Potrzebujesz czterech rzeczy. Jeśli któraś jest już zainstalowana, pomiń ją.

### 1.1 Git
Pobierz i zainstaluj: https://git-scm.com/download/win
Instalator ma dużo okienek. Wszędzie klikaj **Next** (ustawienia domyślne są dobre).

### 1.2 Python
1. Wejdź na https://www.python.org/downloads/ i pobierz najnowszego Pythona 3.
2. Uruchom instalator.
3. **WAŻNE:** na pierwszym ekranie zaznacz pole **„Add python.exe to PATH”** (na dole), dopiero potem kliknij **Install Now**.

### 1.3 .NET SDK 10 (do programu w C#)
Pobierz **.NET SDK** (nie „Runtime”) ze strony https://dotnet.microsoft.com/download i zainstaluj (Next, Next, Install).

### 1.4 Visual Studio z C++ (do programu w C++)
1. Zainstaluj **Visual Studio Community** (darmowe): https://visualstudio.microsoft.com/
2. W instalatorze zaznacz pakiet **„Programowanie aplikacji klasycznych w języku C++”** (po angielsku *Desktop development with C++*).
3. Kliknij **Zainstaluj** i poczekaj (to trwa długo, to normalne).

Nie musisz potem otwierać Visual Studio. Skrypt sam go użyje w tle.

### Jak sprawdzić, że wszystko działa
Naciśnij klawisz **Windows**, wpisz `cmd`, naciśnij Enter. W czarnym oknie wpisz po kolei (każde zatwierdź Enterem):

```
py -3 --version
dotnet --version
git --version
```

Każde polecenie powinno wypisać numer wersji. Jeśli któreś mówi, że „nie jest rozpoznawane”, zainstaluj ten program jeszcze raz (przy Pythonie sprawdź pole PATH) i **uruchom ponownie komputer**.

---

## Część 2. Pobranie projektu (raz)

1. Utwórz na dysku folder, np. `C:\Projekty`.
2. Wejdź do niego w Eksploratorze, kliknij **prawym przyciskiem** w puste miejsce i wybierz **„Otwórz w Terminalu”** (albo wpisz `cmd` w pasku adresu folderu i naciśnij Enter).
3. Wpisz (to jest adres Waszego repozytorium na GitHubie, wklej własny):

```
git clone https://github.com/Gabsid1710/Liczby_w_Przedziale.git
```

4. Repozytorium jest **prywatne**, więc przy pierwszym razie otworzy się okno logowania do GitHuba. Zaloguj się kontem, które ma dostęp do projektu (właściciel musi Cię dodać w *Settings → Collaborators*).
5. Pojawi się folder `Liczby_w_Przedziale`. To jest Twój projekt.

> **Nie pobieraj repozytorium jako ZIP** (przycisk *Download ZIP*). Pliki z danymi mają wtedy inne końce linii i sprawdzanie danych może pokazać błąd. Użyj `git clone`.

Za każdym następnym razem, zanim zaczniesz pracę, wejdź do folderu projektu i wpisz `git pull`, żeby mieć najnowszą wersję.

---

## Część 3. Uruchomienie benchmarku

1. Wejdź do folderu projektu (tam, gdzie widzisz m.in. pliki `benchmark.py`, `instrukcja.md`, `requirements.txt` i folder `Data`).
2. **Kliknij dwa razy plik `uruchom_benchmark.bat`.**
3. Otworzy się czarne okno. **Nie zamykaj go** i **nie ruszaj komputera** (zamknij przeglądarkę, gry, filmy), bo to zakłóca pomiary czasu.
4. Poczekaj. Za pierwszym razem trwa to dłużej (około minuty więcej), bo instaluje się środowisko wirtualne i biblioteki. Całość to zwykle kilka minut.
5. Na końcu zobaczysz napis **GOTOWE**.

### Co zobaczysz w oknie
Skrypt przechodzi 10 kroków. Przy każdym na końcu zobaczysz w podsumowaniu `OK`:

| Krok | Co robi |
|------|---------|
| 1 | Sprawdza, czy masz potrzebne programy |
| 2 | Sprawdza, czy dane nie zostały zmienione |
| 3 | Buduje program C++ |
| 4 | Testuje program C++ |
| 5 | Testuje program C# |
| 6 | Buduje program C# |
| 7 | Mierzy czas programu C++ |
| 8 | Mierzy czas programu C# |
| 9 | Sprawdza, czy wyniki są poprawne |
| 10 | Robi raport |

Jeśli któryś krok pokaże `BŁĄD`, skrypt się zatrzymuje (to celowe). Zobacz Część 5.

---

## Część 4. Gdzie są wyniki

| Co | Gdzie |
|----|-------|
| **Raport końcowy** | `Raport.md` (w głównym folderze projektu) |
| Wykresy do raportu | folder `images` |
| Surowe czasy | `Results\times_cpp.csv` i `Results\times_cs.csv` |
| Wynik sprawdzania danych | `Results\integrity_results.json` |
| Pełny zapis z uruchomienia | `Results\benchmark_run.log` |
| Dane o komputerze i wersjach programów | `Results\benchmark_environment.json` |

`Raport.md` otworzysz w Notatniku albo w Visual Studio Code.

### Wysłanie wyników na GitHuba
W terminalu w folderze projektu:

```
git status
git add .
git commit -m "Nowe wyniki pomiarów i raport"
git push
```

Przy `git status` nie powinny pojawiać się foldery `.venv`, `bin`, `obj`, `x64`. Jeśli się pojawią, daj znać osobie, która robiła projekt.

---

## Część 5. Co zrobić, gdy wyskoczy błąd

Szukaj w oknie linii z napisem **`[BŁĄD]`**. Tam jest powód.

| Co widzisz | Co zrobić |
|------------|-----------|
| „Nie znaleziono Pythona” | Zainstaluj Pythona (punkt 1.2), **zaznacz PATH**, uruchom ponownie komputer, kliknij plik jeszcze raz. |
| Zamiast Pythona otwiera się Microsoft Store | W Windows: *Ustawienia → Aplikacje → Zaawansowane ustawienia aplikacji → Aliasy wykonywania aplikacji* i wyłącz „python.exe”. Potem zainstaluj Pythona ze strony python.org. |
| „Nie znaleziono polecenia dotnet” | Zainstaluj .NET SDK (punkt 1.3), uruchom ponownie komputer. |
| „Nie znaleziono kompilatora C++” | Zainstaluj Visual Studio z pakietem C++ (punkt 1.4). |
| „Kompilacja … nie powiodła się” (C++) | Otwórz `Liczby_w_Przedziale\Liczby_w_Przedziale.slnx` w Visual Studio, ustaw *Release* i *x64*, zbuduj (Ctrl+Shift+B) i zobacz błędy. Wyślij je osobie, która robiła kod. |
| „Weryfikacja danych: FAIL” | Dane albo konfiguracja różnią się od wygenerowanych. Jeśli nic nie zmieniałeś(-aś), pobierz projekt przez `git clone` (nie ZIP). Jeśli zmieniałeś(-aś) pliki w `Data`, przywróć je: `git restore Data experiment_config.json`. |
| „Testy C++ NIE przeszły” lub „Testy C# NIE przeszły” | Pomiar celowo się nie wykonuje. W oknie szukaj linii `[ FAIL ]` (C++) albo nazwy testu z błędem (C#) i wyślij je osobie, która robiła kod. |
| „Instalacja bibliotek nie powiodła się” | Sprawdź internet i kliknij plik jeszcze raz. |
| „Zamknij plik Raport.md w edytorze” | Zamknij `Raport.md` w programie, w którym go otworzyłeś(-aś), i uruchom jeszcze raz. |
| Okno znika zaraz po kliknięciu | Otwórz terminal w folderze projektu i wpisz `uruchom_benchmark.bat`. Zobaczysz komunikat. |
| Błąd dotyczący ścieżki z `#` (folder `Liczby_w_przedziale_c#`) | Zmień nazwę folderu i projektu C# na taką bez znaku `#`. Wyślij informację o tym osobie, która robiła kod. |

Gdy nic nie pomaga: wyślij plik **`Results\benchmark_run.log`** osobie, która robiła kod. Jest tam wszystko, co się wydarzyło.

---

## Część 6. Wersja ręczna (gdy plik .bat nie działa)

W terminalu w folderze projektu wpisz po kolei:

```
py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe benchmark.py
```

To robi to samo co plik `.bat`. Pierwsze polecenie tworzy środowisko wirtualne (folder `.venv`), drugie instaluje biblioteki, trzecie uruchamia benchmark. Pierwsze i drugie robisz tylko raz.

## Opcje (dla dociekliwych)

Dodaj na końcu polecenia (albo wpisz po nazwie pliku `.bat`):

- `--reps 50`: mniej powtórzeń pomiaru (szybciej, ale to nie jest pomiar oficjalny). Domyślnie jest 200.
- `--skip-tests`: pomija testy (tylko do szybkich prób, nie do oficjalnego pomiaru).

Przykład: `uruchom_benchmark.bat --reps 50`

## Ściąga (najważniejsze)

1. `git pull`
2. Dwa razy kliknij `uruchom_benchmark.bat`
3. Poczekaj do napisu **GOTOWE**
4. Otwórz `Raport.md`
