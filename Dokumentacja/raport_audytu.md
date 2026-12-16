# Raport z audytu: Projekt 12 – Słowo, nie fragment (Python / C#)

| | |
|---|---|
| **Audytor** | Kasjopeja, Perseusz |
| **Autorzy projektu** | Wenus, Deimos |
| **Data audytu** | 2026-12-16 |
| **Przedmiot** | archiwum ZIP z projektem, wyniki `benchmark_20261213_152044_640937.csv` |
| **Decyzja** | **Do poprawy przed oddaniem** |

## 1. Podsumowanie

Algorytm działa poprawnie w obu językach, a liczby w raporcie zgadzają się z surowymi danymi. Główny wniosek, że C# był szybszy w badanych przypadkach, pozostaje w mocy.

Przed oddaniem trzeba jednak:

1. **usunąć dane osobowe** z logu i plików `.pyc`;
2. **powtórzyć pomiary C#** po poprawieniu rozgrzewki, bo obecne czasy obejmują niezoptymalizowany kod;
3. **uzupełnić brakujące wymagania**: odczyt tekstu z pliku i polecenie eksportu do PDF;
4. **naprawić PDF**, w którym część liczb jest rozbita na dwie linie.

## 2. Co sprawdzono i jest poprawne

| Sprawdzenie | Wynik |
|---|---|
| Testy Pythona | 13 z 13 przechodzi |
| Algorytm w Pythonie: 200 000 losowych tekstów, porównanie z niezależnym wzorcem | brak różnic |
| Algorytm w C#: 20 000 losowych tekstów, porównanie z niezależnym wzorcem | brak różnic |
| `expected_positions` we wszystkich 24 przypadkach | zgodne z niezależnym wzorcem |
| Kompletność CSV | 1440 prób, po 30 na przypadek i język, wszystkie `correct=True` |
| 447 wartości w tabelach 6.2–6.4 przeliczonych z CSV | wszystkie zgodne |
| Odtworzenie danych przez `generate_data.py` | plik identyczny, SHA-256 zgodne z raportem |

**Ograniczenia audytu.** Sprawdzenia wykonano na Linuksie, z Pythonem 3.13 i .NET 10 zamiast .NET 9. Testów xUnit nie uruchomiono, bo nie było dostępu do pakietów NuGet. Przy sprawdzaniu korzystano z narzędzia AI.

## 3. Lista ustaleń

Klasy: **krytyczne** (zatrzymuje oddanie), **poważne** (wymaganie lub deklaracja bez pełnego wsparcia), **drobne** (utrudnia odbiór, nie zmienia wyniku).

| ID | Ustalenie | Klasa | Stan |
|---|---|---|---|
| A-01 | Dane osobowe w paczce | krytyczne | otwarte |
| A-02 | Za krótka rozgrzewka C# | poważne | otwarte |
| A-03 | Brak odczytu z pliku, atrapy w `Program.cs` | poważne | otwarte |
| A-04 | „Kołowa” walidacja i luka w danych | poważne | otwarte |
| A-05 | Brak polecenia Pandoc | poważne | otwarte |
| A-06 | Rozbite liczby w PDF | poważne | otwarte |
| A-07 | README nie wymienia .NET 9 | poważne | otwarte |
| A-08 | Luki w testach jednostkowych | drobne | otwarte |
| A-09 | Pozostałe błędy składu PDF | drobne | otwarte |
| A-10 | `matplotlib` bez generatora wykresów | drobne | otwarte |
| A-11 | Nieścisłości w opisie metody | drobne | otwarte |

## 4. Szczegóły ustaleń

### A-01. Dane osobowe w paczce (krytyczne)

- **Lokalizacja:** `benchmarks/data/results/benchmark_log_20261213_2.txt` (dwa miejsca) oraz pliki w `src/python/__pycache__/`.
- **Dowód:** zapisano w nich pełną ścieżkę `C:\Users\[nazwa użytkownika]\Desktop\...`. Nazwa użytkownika wygląda na imię.
- **Skutek:** paczka ujawnia dane osobowe i prywatną ścieżkę, mimo że autorzy podpisują się kryptonimami.
- **Jak naprawić:**
  - usunąć katalog `__pycache__`, który i tak nie powinien trafić do paczki;
  - w logu zastąpić początek ścieżki znacznikiem `<PROJEKT>` i zaznaczyć, że to jedyna zmiana;
  - w `run_benchmark.py` i `generate_data.py` wypisywać ścieżki względne;
  - zadbać o to samo w wyjściu `dotnet build`, które też trafia do logu.

**Warunek zamknięcia:** wyszukanie nazwy użytkownika we wszystkich plikach paczki nie daje wyników. Log jest zapisany w UTF-16, więc zwykłe wyszukiwanie może go pominąć.

### A-02. Za krótka rozgrzewka C# (poważne)

- **Lokalizacja:** `Program.cs`, wiersze 95–101; `ROZGRZEWKI = 100` w `run_benchmark.py`.
- **Dowód:** algorytm ma złożoność O(n), ale w wynikach C# czas prawie nie rośnie między 1000 a 10 000 znaków:

| Wariant `slowo_koniec` | 1 000 | 10 000 | 100 000 |
|---|---:|---:|---:|
| Python, mediana [µs] | 26,750 | 279,550 | 3 210,950 |
| C#, mediana [µs] | 3,200 | 7,150 | 47,250 |

- **Przyczyna:** .NET najpierw wykonuje kod w wersji niezoptymalizowanej, a w pełni optymalizuje go dopiero po pewnym czasie, w tle. Sto wywołań dla krótkiego tekstu trwa poniżej milisekundy, więc optymalizacja nie zdąży się zakończyć.

Potwierdza to próba kontrolna na innym komputerze (mediany C# dla `slowo_na_koncu`, w µs):

| Rozgrzewka | 1 000 | 10 000 | 100 000 |
|---|---:|---:|---:|
| obecna, 100 wywołań | 6,29 | 11,36 | 57,44 |
| czasowa, 5 rund po 500 ms | 0,44 | 3,90 | 38,53 |

- **Skutek:** czasy C# są zawyżone, najmocniej dla 1000 znaków. Redukcje 81,72–92,86% dla tej długości są prawdopodobnie zaniżone. Kierunek wniosku się nie zmienia.
- **Jak naprawić:** przed pierwszym pomiarem rozgrzać algorytm na wszystkich przypadkach, licząc czas zamiast wywołań:

```csharp
for (int runda = 0; runda < 5; runda++)
{
    Stopwatch zegar = Stopwatch.StartNew();

    while (zegar.ElapsedMilliseconds < 500)
    {
        foreach (Przypadek p in dane.Cases)
        {
            _ = WordSearchAlgorithm.FindWordCore(p.Text, p.Pattern);
        }
    }

    // Czas na zakończenie optymalizacji w tle.
    Thread.Sleep(200);
}
```

**Warunek zamknięcia:** nowy przebieg z nowym plikiem CSV, w którym czas C# rośnie w przybliżeniu proporcjonalnie do długości tekstu. Tabele, wykresy i wnioski przeliczone z nowych danych. Starego CSV nie należy nadpisywać.

### A-03. Brak odczytu z pliku, atrapy w `Program.cs` (poważne)

- **Lokalizacja:** `Program.cs`, wiersze 30–37; `word_search.py`, który nie ma punktu wejścia.
- **Dowód:** zadanie mówi o tekście „z pliku”, ale programu nie da się uruchomić na własnym pliku. C# po podaniu `plik.txt kot` ignoruje argumenty i wypisuje „Aplikacja C# została uruchomiona poprawnie”. Tryb `--test` wypisuje tylko „Tryb testowy zostanie uruchomiony po przygotowaniu testów”.
- **Skutek:** wymaganie nie jest spełnione, a komunikat sugeruje sukces, choć nic nie zostało wykonane.
- **Jak naprawić:** dodać w obu językach uruchamianie z argumentami `plik wzorzec`, opisać je w README i usunąć atrapy.

W Pythonie plik trzeba otworzyć z `newline=""`. Domyślny `open()` zamienia `\r\n` na `\n`, co zmienia indeksy i łamie regułę, że CR nie jest separatorem:

```python
with open(sciezka, encoding="ascii", newline="") as plik:
    tekst = plik.read()
```

| Odczyt pliku `kot\r\nkot`, wzorzec `kot` | Wynik | Ocena |
|---|---|---|
| domyślny `open()` | `[0, 4]` | błędny |
| `open(..., newline="")` | `[5]` | poprawny |

**Warunek zamknięcia:** oba programy dają te same pozycje dla tego samego pliku z końcami linii `\r\n`.

### A-04. „Kołowa” walidacja i luka w danych (poważne)

- **Lokalizacja:** `generate_data.py`, funkcje `znajdz_oczekiwane_pozycje` (wiersze 144–200) i `generuj_przypadki`.
- **Dowód 1:** `expected_positions` liczy trzecia kopia tego samego algorytmu. PASS oznacza więc tylko, że trzy kopie są zgodne.
- **Dowód 2:** w żadnym z 24 przypadków nie ma słowa o długości wzorca, które się od niego różni. Implementacja porównująca wyłącznie długości słów też dostałaby PASS.
- **Dowód 3:** warianty `brak_trafien` i `fragmenty_dluzszych_slow` to jedno słowo długości całego tekstu, np. 100 000 liter. Nie przypominają zwykłego tekstu.
- **Skutek:** walidacja nie wykryłaby części błędów, a wyniki słabo opisują typowe teksty. Obecne wyniki są poprawne, co potwierdzono osobno w punkcie 2.
- **Jak naprawić:** zastąpić funkcję niezależnym wzorcem odniesienia. Wyrażeń regularnych wolno użyć tylko w generatorze i testach, nie w algorytmie:

```python
import re

SEP = r" \t\n.,;:!?"

def oracle(tekst, wzorzec):
    rx = rf"(?<![^{SEP}]){re.escape(wzorzec)}(?![^{SEP}])"
    return [m.start() for m in re.finditer(rx, tekst)]
```

Wypełnienie tekstów warto budować z wielu słów różnej długości, w tym ośmioliterowych, np. `algorytx`.

**Warunek zamknięcia:** dane wygenerowane ponownie, a pomiary wykonane razem z poprawką A-02.

### A-05. Brak polecenia Pandoc (poważne)

- **Lokalizacja:** `README.md` i `raport.md`.
- **Dowód:** zadanie wymaga PDF „wraz z poleceniem eksportu”. Nie ma go w żadnym z tych plików.
- **Skutek:** nie da się odtworzyć PDF według dokumentacji.
- **Jak naprawić:** dopisać do README polecenie uruchamiane z głównego katalogu projektu:

```bash
pandoc raport.md -o raport.pdf --pdf-engine=xelatex --toc --columns=200 -V lang=pl -V geometry:a4paper,margin=2.5cm -V fontsize=11pt --resource-path=.
```

**Warunek zamknięcia:** PDF wygenerowany tym poleceniem w czystej kopii projektu.

### A-06. Rozbite liczby w PDF (poważne)

- **Lokalizacja:** `raport.pdf`, strona 8, tabela „Mediany i miary rozrzutu — Python”, kolumny Q1 i Q3.
- **Dowód:** we wszystkich siedmiu niepustych wierszach dla 100 000 znaków liczby są podzielone na dwie linie. Zamiast `2 715,700` widać `2`, a pod spodem `715,700`.
- **Skutek:** kwartyle można odczytać błędnie. Jakość PDF jest jednym z kryteriów oceny.
- **Jak naprawić:** dodać `--columns=200`, jak w poleceniu z A-05. Przy próbnym eksporcie liczby przestały się łamać. Pomoże też uproszczenie tabel opisane w A-09.

**Warunek zamknięcia:** każda liczba w tabelach nowego PDF mieści się w jednej linii.

### A-07. README nie wymienia .NET 9 (poważne)

- **Lokalizacja:** `README.md`, sekcja „Wymagania”.
- **Dowód:** README podaje tylko .NET SDK 10.0.401, a projekty są ustawione na `net9.0`. Z samym .NET 10 program dla .NET 9 kończy się komunikatem „You must install or update .NET to run this application”.
- **Skutek:** na czystym komputerze benchmark i testy C# mogą się nie uruchomić.
- **Jak naprawić:** dopisać do wymagań .NET Runtime 9.0 (raport podaje 9.0.23) albo zmienić oba pliki `.csproj` na `net10.0`. Druga opcja wymaga też zmiany ścieżki `SCIEZKA_DLL_CSHARP` w `run_benchmark.py` i nowych pomiarów.

**Warunek zamknięcia:** testy i benchmark działają na komputerze przygotowanym wyłącznie według README.

### A-08. Luki w testach jednostkowych (drobne)

- **Lokalizacja:** `test_word_search.py` i `UnitTest1.cs`.
- **Dowód:**

| Przypadek | Python | C# |
|---|---|---|
| Kilka separatorów z rzędu | brak | brak |
| Tekst z samych separatorów | brak | brak |
| Wzorzec dłuższy od tekstu | brak | brak |
| Wzorzec równy całemu tekstowi | brak | brak |
| Wzorzec na końcu dłuższego słowa (`akot`) | brak | jest |
| Odrzucenie każdego separatora we wzorcu | tylko spacja | jest |

- **Skutek:** przyszła zmiana w kodzie może wprowadzić błąd, którego testy nie wykryją.
- **Jak naprawić:** wspólny plik JSON czytany przez oba zestawy testów. Wartość `"blad": true` oznacza, że funkcja ma odrzucić wzorzec:

```json
[
  {"tekst": "kot,  ;kot", "wzorzec": "kot", "oczekiwane": [0, 7]},
  {"tekst": " \t\n.,;:!?", "wzorzec": "kot", "oczekiwane": []},
  {"tekst": "kot", "wzorzec": "kotek", "oczekiwane": []},
  {"tekst": "kot", "wzorzec": "kot", "oczekiwane": [0]},
  {"tekst": "akot kotx kot", "wzorzec": "kot", "oczekiwane": [10]},
  {"tekst": "kos kat kot", "wzorzec": "kot", "oczekiwane": [8]},
  {"tekst": "kot\r\nkot", "wzorzec": "kot", "oczekiwane": [5]},
  {"tekst": "kot", "wzorzec": "ko t", "blad": true},
  {"tekst": "kot", "wzorzec": "ko\tt", "blad": true},
  {"tekst": "kot", "wzorzec": "ko\nt", "blad": true},
  {"tekst": "kot", "wzorzec": "ko.t", "blad": true},
  {"tekst": "kot", "wzorzec": "ko,t", "blad": true},
  {"tekst": "kot", "wzorzec": "ko;t", "blad": true},
  {"tekst": "kot", "wzorzec": "ko:t", "blad": true},
  {"tekst": "kot", "wzorzec": "ko!t", "blad": true},
  {"tekst": "kot", "wzorzec": "ko?t", "blad": true}
]
```

**Warunek zamknięcia:** oba zestawy testów czytają ten sam plik i przechodzą wszystkie przypadki.

### A-09. Pozostałe błędy składu PDF (drobne)

- **Lokalizacja:** `raport.pdf` i odpowiadające mu miejsca w `raport.md`.
- **Skutek:** raport trudniej się czyta, ale wartości się nie zmieniają.

| Problem | Strona | Jak naprawić |
|---|---|---|
| Trzy tabele są rozcięte między stronami (mediany C#, mediany Python, porównanie median) | 6–9 | Zamiast czterech tabel w 6.2 i 6.3 zrobić dwie, po jednej na język: Wariant, Długość, Min, Mediana, IQR, Max |
| Na dole strony zostaje nagłówek „Mediany i miary rozrzutu — Python” z dwoma wierszami tabeli | 7 | Jak wyżej; w razie potrzeby dodać `\newpage` przed nagłówkiem |
| Opisy osi i legenda skrótów na Wykresie 2 są nieczytelne | 10 | Ułożyć panele jeden pod drugim i zwiększyć czcionkę albo usunąć wykres, bo te same mediany są w tabeli 6.4 |
| Podpisy są podwójne: „Wykres 1 – …” i „Rysunek 1: …” | 9–10 | Usunąć ręczne wiersze „Wykres 1 – …” i „Wykres 2 – …” |
| Podpis „Wykres 2” jest na innej stronie niż sam wykres | 9–10 | Jak wyżej |
| Złożoność wyświetla się jako „(O(n))” zamiast wzoru | 3 | Zapisać w Markdown `$O(n)$` i `$n$` |

**Warunek zamknięcia:** nowy PDF przejrzany strona po stronie.

### A-10. `matplotlib` bez generatora wykresów (drobne)

- **Lokalizacja:** `requirements.txt`.
- **Dowód:** żaden plik `.py` nie importuje `matplotlib`. Pozostałe pozycje na liście to jej zależności albo również nieużywane pakiety.
- **Skutek:** README każe instalować zbędne biblioteki, a wykresów nie da się odtworzyć z CSV.
- **Jak naprawić:** są dwie możliwości:
  - **dołączyć skrypt tworzący wykresy.** To lepsze rozwiązanie, bo po A-02 wykresy i tak trzeba wygenerować od nowa;
  - jeśli skryptu nie będzie, usunąć `requirements.txt`, krok instalacji z README i odwołania w raporcie (sekcje 5.2 i 11).

**Warunek zamknięcia:** lista zależności odpowiada temu, czego używa kod w paczce.

### A-11. Nieścisłości w opisie metody (drobne)

- **Lokalizacja:** `raport.md`, sekcje 4.1, 4.3, 6.1, 7.4 i 9.
- **Skutek:** opis nie oddaje dokładnie tego, co wykonał program.

| Zapis w raporcie | Stan faktyczny | Jak naprawić |
|---|---|---|
| Rozgrzewka opisana tylko dla C# | `run_benchmark.py` wykonuje 100 wywołań także w Pythonie | Dopisać rozgrzewkę Pythona |
| Wartości 0,000 µs wynikają z zaokrąglenia | W surowym CSV też jest 0,0; czasy są zapisane z krokiem 0,1 µs | Wyjaśnić to rozdzielczością zegara |
| Brak informacji o kolejności pomiarów | Zawsze najpierw cały Python, potem cały C# | Dopisać w ograniczeniach |

**Warunek zamknięcia:** opis zgodny z kodem użytym w ostatecznym przebiegu.

## 5. Kolejność poprawek

1. **Kod i testy:** A-03, A-04, A-07, A-08 i rozgrzewka z A-02.
2. **Nowy przebieg benchmarku** z nowym identyfikatorem.
3. **Raport:** przeliczenie tabel, wykresów i wniosków oraz A-09, A-10 i A-11.
4. **Eksport PDF:** A-05 i A-06.
5. **Na końcu A-01:** czyszczenie paczki, bo nowy przebieg może ponownie utworzyć `__pycache__` i log z prywatną ścieżką.
6. **Kontrola:** rozpakowanie ZIP do czystego katalogu i przejście projektu wyłącznie według README.

## 6. Protokół retestu

Wypełnia się po poprawkach. Ustalenia bez dowodu nie należy zamykać.

| ID | Dowód po poprawce | Data | Stan |
|---|---|---|---|
| A-01 | | | otwarte |
| A-02 | | | otwarte |
| A-03 | | | otwarte |
| A-04 | | | otwarte |
| A-05 | | | otwarte |
| A-06 | | | otwarte |
| A-07 | | | otwarte |
| A-08 | | | otwarte |
| A-09 | | | otwarte |
| A-10 | | | otwarte |
| A-11 | | | otwarte |

Projekt jest oddawany jako archiwum ZIP, dlatego braku repozytorium nie uznano za błąd.
