# Raport z audytu: Projekt 12 – Słowo, nie fragment (Python / C#)

| | |
|---|---|
| **Audytor** | Kasjopeja, Perseusz |
| **Autorzy projektu** | Wenus, Deimos |
| **Data audytu** | 2026-12-17 |
| **Przedmiot** | archiwum ZIP z projektem |
| **Zakres** | eksport do PDF, tabele w raporcie, README, zależności, testy jednostkowe |
| **Decyzja** | **Do poprawy przed oddaniem** |

## 1. Podsumowanie

W sprawdzonym zakresie są do poprawy dwie rzeczy poważne i trzy drobne. Najważniejsze są błędy w PDF, gdzie część liczb jest rozbita na dwie linie, oraz brak wymaganego polecenia Pandoc. Zadanie wymienia jakość PDF wśród kryteriów dobrej oceny.

Poprawki nie wymagają zmian w algorytmie ani powtarzania pomiarów.

## 2. Lista ustaleń

Klasy: **poważne** (wymaganie niespełnione lub wynik można źle odczytać), **drobne** (utrudnia odbiór albo utrzymanie projektu, nie zmienia wyników).

| ID | Ustalenie | Klasa | Stan |
|---|---|---|---|
| A-01 | Błędy w PDF po eksporcie z Pandoc | poważne | otwarte |
| A-02 | Tabele rozcięte między stronami i niejednolite | drobne | otwarte |
| A-03 | Brak polecenia Pandoc w README | poważne | otwarte |
| A-04 | Zbędny `requirements.txt` i `matplotlib` | drobne | otwarte |
| A-05 | Brakujące przypadki w testach | drobne | otwarte |

## 3. Szczegóły ustaleń

### A-01. Błędy w PDF po eksporcie z Pandoc (poważne)

- **Lokalizacja:** `raport.pdf`, strony 3 i 8–10, oraz odpowiadające im miejsca w `raport.md`.
- **Skutek:** kwartyle w tabeli można odczytać błędnie, a podpisy i Wykres 2 są nieczytelne lub mylące.

| Problem | Strona | Jak naprawić |
|---|---|---|
| W tabeli median Pythona wartości Q1 i Q3 dla 100 000 znaków są rozbite na dwie linie: zamiast `2 715,700` widać `2`, a pod spodem `715,700` | 8 | Dodać do polecenia `--columns=200` (A-03) |
| Wykresy mają po dwa podpisy: „Wykres 1 – …” i automatyczny „Rysunek 1: …” | 9–10 | Usunąć z `raport.md` ręczne wiersze „Wykres 1 – …” i „Wykres 2 – …” |
| Podpis „Wykres 2” jest na innej stronie niż sam wykres | 9–10 | Jak wyżej |
| Opisy osi i legenda skrótów na Wykresie 2 są za małe | 10 | Ułożyć trzy panele jeden pod drugim z większą czcionką albo usunąć wykres, bo te same mediany są w tabeli 6.4 |
| Złożoność wyświetla się jako „(O(n))” zamiast wzoru | 3 | Zapisać `$O(n)$` i `$n$` zamiast `\(O(n)\)` i `\(n\)` |

**Warunek zamknięcia:** nowy PDF przejrzany strona po stronie, bez żadnego z powyższych problemów.

### A-02. Tabele rozcięte między stronami i niejednolite (drobne)

- **Lokalizacja:** `raport.pdf`, strony 6–9; `raport.md`, sekcje 6.2–6.4.
- **Dowód:**
  - trzy tabele są rozcięte: mediany C# (strony 6–7), mediany Pythona (7–8) i porównanie median (8–9);
  - tabele median C# i Pythona mają te same kolumny, ale różne szerokości: pierwsza jest wąska i wyśrodkowana, druga rozciągnięta na całą stronę;
  - na dole strony 7 zostaje nagłówek „Mediany i miary rozrzutu — Python” z dwoma wierszami tabeli.
- **Skutek:** trudno porównać wyniki obu języków.
- **Jak naprawić:**

1. W sekcjach 6.2 i 6.3 zastąpić cztery tabele dwiema, po jednej na język:

```markdown
| Wariant | Długość | Min | Mediana | IQR | Max |
|:---|---:|---:|---:|---:|---:|
| brak_trafien | 1 000 | 4,600 | 4,900 | 0,200 | 18,400 |
```

2. Przed nagłówkami 6.2, 6.3 i 6.4 wstawić `\newpage`, żeby każda tabela zaczynała się na nowej stronie.
3. W sekcji 4.4 dopisać, że średnie, kwartyle i liczba wartości odstających są w logu benchmarku. Sekcja 7.3 powołuje się na liczbę wartości odstających, której w nowych tabelach nie będzie.

Po próbnym wprowadzeniu kroków 1 i 2 oraz eksporcie poleceniem z A-03 każda z trzech tabel zmieściła się na jednej stronie, a liczby się nie łamały.

**Warunek zamknięcia:** żadna tabela z wynikami nie jest podzielona, a obie tabele językowe mają ten sam układ.

### A-03. Brak polecenia Pandoc w README (poważne)

- **Lokalizacja:** `README.md`.
- **Dowód:** zadanie wymaga PDF „wraz z poleceniem eksportu”. Nie ma go ani w README, ani w raporcie.
- **Skutek:** wymaganie nie jest spełnione i nie da się odtworzyć PDF według dokumentacji.
- **Jak naprawić:** dopisać do README sekcję:

````markdown
## 6. Eksport raportu do PDF

Wymagane są Pandoc oraz XeLaTeX (np. z dystrybucji MiKTeX).
Polecenie należy uruchomić w głównym katalogu projektu:

```powershell
pandoc raport.md -o raport.pdf --pdf-engine=xelatex --toc --columns=200 -V lang=pl -V geometry:a4paper,margin=2.5cm -V fontsize=11pt --resource-path=.
```
````

**Warunek zamknięcia:** `raport.pdf` wygenerowany tym poleceniem w czystej kopii projektu.

### A-04. Zbędny `requirements.txt` i `matplotlib` (drobne)

- **Lokalizacja:** `requirements.txt`, `README.md`, `raport.md`.
- **Dowód:** kod Pythona importuje tylko bibliotekę standardową i własny moduł `word_search`. Nie używa `matplotlib` ani żadnego z pozostałych 10 pakietów z listy.
- **Skutek:** README każe instalować biblioteki, których projekt nie potrzebuje.
- **Jak naprawić:**

| Miejsce | Zmiana |
|---|---|
| `requirements.txt` | Usunąć plik |
| `README.md`, sekcja 1 | Usunąć krok „Instalacja wymaganych bibliotek” i dopisać, że projekt nie wymaga zewnętrznych bibliotek Pythona |
| `README.md`, sekcja 5 | Usunąć wiersz o `requirements.txt` |
| `raport.md`, sekcje 5.2 i 11 | Usunąć zdania odsyłające do `requirements.txt` |
| `raport.md`, tabela w 5.2 | Przy Matplotlib zaznaczyć, że posłużył tylko do przygotowania wykresów i nie jest potrzebny do uruchomienia projektu |

Jeśli wykresy nie powstały w Matplotlib, wiersz w tabeli 5.2 należy usunąć i podać użyte narzędzie. Jeśli autorzy dołączą skrypt tworzący wykresy, `matplotlib` powinien zostać na liście.

**Warunek zamknięcia:** testy Pythona, generator i benchmark działają w nowym środowisku bez instalowania pakietów, a w plikach nie ma odwołań do `requirements.txt`.

### A-05. Brakujące przypadki w testach (drobne)

- **Lokalizacja:** `tests/python/test_word_search.py` i `tests/csharp/WordSearchTests/UnitTest1.cs`.
- **Dowód:**

| Przypadek | Python | C# |
|---|---|---|
| Kilka separatorów z rzędu | brak | brak |
| Tekst z samych separatorów | brak | brak |
| Wzorzec dłuższy od tekstu | brak | brak |
| Wzorzec równy całemu tekstowi | brak | brak |
| Wzorzec na końcu innego słowa (`akot`) | brak | jest |
| Odrzucenie każdego separatora we wzorcu | tylko spacja | jest |

- **Skutek:** testy mogą nie wykryć błędu wprowadzonego przy późniejszej zmianie kodu. Obecny algorytm przechodzi wszystkie te przypadki.
- **Jak naprawić:** dodać poniższe testy. Zawierają też dodatkowy przypadek słów tej samej długości co wzorzec (`kos`, `kat`).

**Python**, w klasie `TestFindWord`:

```python
    def test_kilka_separatorow_z_rzedu(self):
        self.assertEqual(find_word("kot,  ;kot", "kot"), [0, 7])

    def test_tekst_z_samych_separatorow(self):
        self.assertEqual(find_word(" \t\n.,;:!?", "kot"), [])

    def test_wzorzec_dluzszy_od_tekstu(self):
        self.assertEqual(find_word("kot", "kotek"), [])

    def test_wzorzec_rowny_calemu_tekstowi(self):
        self.assertEqual(find_word("kot", "kot"), [0])

    def test_wzorzec_na_koncu_lub_poczatku_innego_slowa(self):
        self.assertEqual(find_word("akot kotx kot", "kot"), [10])

    def test_slowo_tej_samej_dlugosci(self):
        self.assertEqual(find_word("kos kat kot", "kot"), [8])

    def test_odrzuca_kazdy_separator_we_wzorcu(self):
        for separator in " \t\n.,;:!?":
            with self.subTest(separator=separator):
                with self.assertRaises(ValueError):
                    find_word("kot", "ko" + separator + "t")
```

**C#**, w klasie `WordSearchTests`:

```csharp
    [Theory]
    [InlineData("kot,  ;kot", "kot", new[] { 0, 7 })]
    [InlineData(" \t\n.,;:!?", "kot", new int[0])]
    [InlineData("kot", "kotek", new int[0])]
    [InlineData("kot", "kot", new[] { 0 })]
    [InlineData("akot kotx kot", "kot", new[] { 10 })]
    [InlineData("kos kat kot", "kot", new[] { 8 })]
    public void FindWord_HandlesEdgeCases(
        string text, string pattern, int[] expected)
    {
        var result = WordSearchAlgorithm.FindWord(text, pattern);

        Assert.Equal(expected, result);
    }
```

Po dodaniu testów Pythona przeszło 20 z 20. Testy C# sprawdzono z uproszczonym zamiennikiem xUnit na .NET 10, bo pakiety NuGet nie były dostępne; przeszło 30 z 30 przypadków.

**Warunek zamknięcia:** oba zestawy uruchomione poleceniami z README, bez błędów.

## 4. Kolejność poprawek

1. Testy (A-05).
2. Usunięcie zależności i zmiany w README (A-04, A-03).
3. Poprawki w `raport.md` (A-01, A-02).
4. Eksport PDF poleceniem z README i przejrzenie wszystkich stron.
5. Rozpakowanie ZIP do czystego katalogu i przejście projektu według README.

## 5. Protokół retestu

Wypełnia się po poprawkach. Ustalenia bez dowodu nie należy zamykać.

| ID | Dowód po poprawce | Data | Stan |
|---|---|---|---|
| A-01 | | | otwarte |
| A-02 | | | otwarte |
| A-03 | | | otwarte |
| A-04 | | | otwarte |
| A-05 | | | otwarte |

## 6. Uwagi o audycie

Raport obejmuje wyłącznie zakres podany na początku i nie ocenia pozostałych części projektu. Przy sprawdzaniu korzystano z narzędzia AI.
