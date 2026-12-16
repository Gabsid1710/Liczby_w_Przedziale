---
title: "Raport z porównania wydajności implementacji algorytmu Liczby w przedziale"
author: "Zespół nr 1 – Gwiezdna Legenda (Kryptonimy: Kasjopeja i Perseusz)"
date: "2026-12-16 09:33:03"
lang: pl-PL
---

# Raport z porównania wydajności implementacji algorytmu „Liczby w przedziale”

## 1. Cel projektu i opis zadania

### 1.1 Cel
Celem projektu jest implementacja i porównanie dwóch równoważnych wersji algorytmu w językach C++ i C#. Porównanie pozwala ocenić wydajność obu implementacji dla różnych rozmiarów danych i zestawów testowych, przy zachowaniu poprawności oraz powtarzalności pomiarów.

Dane wejściowe składają się z rekordów zawierających identyfikator `ID` oraz całkowitą wartość `value`. Zadaniem algorytmu jest wybranie identyfikatorów rekordów, których wartość mieści się w zadanym przedziale domkniętym `[lo, hi]`. Przedział, w którym `lo > hi`, jest uznawany za nieprawidłowy. Wyniki zachowują kolejność rekordów z danych wejściowych. W przypadku pustych danych lub braku pasujących rekordów zwracana jest pusta lista.

Pomiar czasu obejmuje wyłącznie wykonanie algorytmu i utworzenie listy wynikowej, bez wczytywania danych i zapisywania plików. Obie implementacje są uruchamiane na tych samych zestawach danych, a wyniki wielu powtórzeń są analizowane z wykorzystaniem statystyk opisowych, median i rozstępu międzykwartylowego.

### 1.2 Co zawiera projekt?

Projekt składa się z następujących elementów:

**Implementacje i testy**

- `Liczby_w_Przedziale/` – implementacja algorytmu w C++ wraz z projektem testowym.

- `Liczby_w_przedziale_c#/` – implementacja algorytmu w C# wraz z projektem testowym.

**Generowanie i przechowywanie danych**

- `DataGenerator/` – program w C++ generujący zestawy danych testowych.

- `Data/` – wygenerowane pliki z rekordami oraz `manifest.txt`.

- `experiment_config.json` – konfiguracja eksperymentu, obejmująca m.in. ziarno generatora, rozmiary danych i przedziały.

- `generate_data.py` – uruchamia generator i przygotowuje `environment_manifest.json` zawierający sumy kontrolne SHA-256.

- `validate_data.py` – sprawdza integralność konfiguracji i wygenerowanych danych przed rozpoczęciem benchmarku.

**Benchmark i analiza wyników**

- `benchmark.py` – główny skrypt automatyzujący cały proces: walidację danych, testy, kompilację, pomiary czasu i analizę.

- `Results/` – surowe wyniki pomiarów CSV, raport weryfikacji integralności, informacje o środowisku i log uruchomienia.

- `DataAnalyzer/` – program w Pythonie obliczający statystyki, porównujący wyniki i generujący wykresy.

- `Raport.md` i `images/` – wygenerowany raport z analizy oraz przedstawiające wyniki wykresy.

**Dokumentacja i konfiguracja**

- `README.md` – instrukcja uruchomienia projektu, wymagania i opis przebiegu benchmarku.

- `requirements.txt` – lista wymaganych bibliotek Pythona.

- `Dokumentacja/` – opisy działania poszczególnych programów, ułatwiające zrozumienie projektu i współpracę w zespole.

## 2. Karta eksperymentu E01

### 2.1. Cel i pytanie badawcze

**Cel eksperymentu:** Porównanie wydajności dwóch implementacji algorytmu „Liczby w przedziale” napisanych w C++ i C#.

**Pytanie badawcze:** Czy implementacja algorytmu w C++ osiąga krótszy czas wykonania niż równoważna implementacja w C#, niezależnie od rozmiaru danych i rodzaju zestawu testowego?

### 2.2. Hipotezy

- **Hipoteza badawcza (H1):** Implementacja w C++ osiągnie niższy medianowy czas wykonania niż implementacja w C# w większości badanych przypadków.

 - **Hipoteza zerowa (H0):** Nie występuje systematyczna różnica median czasu wykonania między implementacjami w badanych wariantach.

### 2.3. Zmienne eksperymentu

**Zmienna niezależna:** Język programowania, w którym zaimplementowano algorytm:

- C++,

- C#.

Dodatkowo badane są następujące warianty danych wejściowych:

- rozmiar zestawu: 1 000, 10 000 i 100 000 rekordów,

- udział rekordów spełniających warunek: 0%, 1%, 50% i 100%,

- rodzaj przedziału: Boundary, Negative i Single.

**Zmienna zależna:** Czas wykonania algorytmu wraz z utworzeniem listy wynikowej, mierzony w nanosekundach (ns).

### 2.4. Zmienne kontrolowane i zakłócające

W celu zapewnienia porównywalności wyników kontrolowane są:

- identyczne zestawy danych wejściowych dla obu implementacji,

- takie same granice przedziałów,

- konfiguracja kompilacji Release x64,

- zakres mierzonej operacji,

- sposób walidacji wyników,

- liczba powtórzeń pomiaru.

### 2.5. Procedura pomiarowa

- Przed pomiarami wykonywanych jest 50 niemierzonych wywołań rozgrzewających implementację C#.

- Dla każdego wariantu zestawu danych wykonywanych jest domyślnie 200 powtórzeń pomiarowych.

- Czas wykonania mierzony jest osobno dla każdej implementacji.

- Wyniki są zapisywane w plikach CSV.

 ### 2.6. Ograniczenia eksperymentu

Na wyniki mogą wpływać również czynniki niezależne od algorytmu, takie jak obciążenie procesora, działające w tle procesy oraz mechanizmy optymalizacji środowiska uruchomieniowego. Ich wpływ jest ograniczany przez wykonywanie pomiarów w tym samym środowisku i stosowanie wielu powtórzeń.





## 3. Środowisko i wersjonowana konfiguracja

| Warstwa / czynnik | Wartość / polecenie / źródło dowodu | Decyzja (wymóg odtworzenia) |
|---|---|---|
| Dane wejściowe | Sumy SHA-256 z `environment_manifest.json` oraz fingerprinty z `Data/manifest.txt` | **Wymagane identyczne** |
| Konfiguracja eksperymentu | Plik `experiment_config.json` | **Wymagane identyczne** |
| Kompilator C++ | MSVC v145, ISO C++20, Windows 10 SDK, tryb Release x64 | **Wymagane identyczne** |
| Środowisko C# / .NET | Polecenie `dotnet --version` — .NET SDK 10.0.401, tryb Release x64 | **Wymagane identyczne** |
| Środowisko Pythona | Polecenie `py --version` — CPython 3.14.0 | **Dopuszczona różnica** |
| Zależności Pythona | Plik `requirements.txt` | **Wymagane identyczne** |
| System operacyjny | Windows 11 x64 | **Dopuszczona różnica** |
| Sprzęt (CPU / RAM) | Menedżer zadań / Informacje o systemie — 12th Gen Intel Core i7-1265U, 16 GB RAM DDR4 | **Informacja opisowa** |

## Weryfikacja przed analizą pomiarów

Przed rozpoczęciem analizy statystycznej wykonano weryfikację integralności konfiguracji eksperymentu oraz zbiorów danych. Sprawdzono zgodność sum kontrolnych SHA-256 i fingerprintów z wartościami zapisanymi w manifestach.

## 4. Rejestr dowodów

| ID | Deklaracja | Dowód źródłowy | Sposób sprawdzenia | Stan |
|---|---|---|---|---|
| D01 | Oba warianty otrzymały dokładnie te same dane wejściowe | `Data/manifest.txt`, `environment_manifest.json`, `integrity_results.json` | Porównanie SHA-256 i fingerprintów | PASS |
| D02 | Wszystkie zapisane próby pomiarowe zostały oznaczone jako poprawne. | `Results/times_cpp.csv`, `Results/times_cs.csv` | Sprawdzenie siódmej kolumny `correct` we wszystkich zapisanych rekordach. | PASS |
| D03 | Wyznaczone mediany C++ i C# w tabelach wynikowych są zgodne ze stanem surowym. | Pliki surowe CSV i skrypt `main.py` | Ponowne automatyczne przeliczenie mediany z surowych pomiarów czasowych. | PASS |
| D04 | Wykresy porównawcze przedstawiają te same dane co tabele w raporcie. | Pliki PNG w `images/` oraz surowe pliki CSV | Porównanie median, kompletności wykresów, opisów osi, jednostek i legendy. | PASS |
## 5. Analiza wyników

### 5.1. Podstawowe statystyki czasowe

Min, max, zakres, średnia arytmetyczna i mediana.

#### Rozmiar danych: 1000 rekordów

| Język | Zestaw | Min [ns] | Max [ns] | Zakres [ns] | Średnia [ns] | Mediana [ns] |
|---|---|---:|---:|---:|---:|---:|
| C++ | `All_Boundary` | 2700 | 6700 | 4000 | 2920.5 | 2800 |
| C# | `All_Boundary` | 1600 | 372100 | 370500 | 3888.5 | 2000 |
| C++ | `All_Negative` | 2700 | 4500 | 1800 | 2886.5 | 2800 |
| C# | `All_Negative` | 1400 | 2300 | 900 | 1605.5 | 1600 |
| C++ | `All_Single` | 2700 | 10700 | 8000 | 2952.5 | 2800 |
| C# | `All_Single` | 1400 | 147700 | 146300 | 2296 | 1600 |
| C++ | `Half_Boundary` | 2600 | 15500 | 12900 | 2917.5 | 2700 |
| C# | `Half_Boundary` | 2100 | 39400 | 37300 | 3751 | 3200 |
| C++ | `Half_Negative` | 2600 | 7500 | 4900 | 2839.5 | 2700 |
| C# | `Half_Negative` | 1200 | 514000 | 512800 | 5866.5 | 3100 |
| C++ | `Half_Single` | 2700 | 7800 | 5100 | 2854.5 | 2800 |
| C# | `Half_Single` | 800 | 4400 | 3600 | 1242.5 | 1200 |
| C++ | `Low_Boundary` | 1500 | 7900 | 6400 | 1716.5 | 1600 |
| C# | `Low_Boundary` | 500 | 6800 | 6300 | 703 | 600 |
| C++ | `Low_Negative` | 1500 | 8100 | 6600 | 1669.5 | 1600 |
| C# | `Low_Negative` | 500 | 4400 | 3900 | 651.5 | 600 |
| C++ | `Low_Single` | 1500 | 6600 | 5100 | 1628 | 1600 |
| C# | `Low_Single` | 500 | 5900 | 5400 | 689.5 | 600 |
| C++ | `None_Boundary` | 1100 | 5300 | 4200 | 1269 | 1200 |
| C# | `None_Boundary` | 500 | 13400 | 12900 | 1071 | 500 |
| C++ | `None_Negative` | 1200 | 5100 | 3900 | 1247.5 | 1200 |
| C# | `None_Negative` | 500 | 6700 | 6200 | 604 | 600 |
| C++ | `None_Single` | 1300 | 4900 | 3600 | 1365.5 | 1300 |
| C# | `None_Single` | 400 | 2700 | 2300 | 517.5 | 500 |

#### Rozmiar danych: 10000 rekordów

| Język | Zestaw | Min [ns] | Max [ns] | Zakres [ns] | Średnia [ns] | Mediana [ns] |
|---|---|---:|---:|---:|---:|---:|
| C++ | `All_Boundary` | 12400 | 39900 | 27500 | 13333 | 13100 |
| C# | `All_Boundary` | 18600 | 200000 | 181400 | 29294 | 21500 |
| C++ | `All_Negative` | 12600 | 26800 | 14200 | 13984 | 13300 |
| C# | `All_Negative` | 18100 | 151000 | 132900 | 27296 | 20900 |
| C++ | `All_Single` | 12100 | 41800 | 29700 | 13306.5 | 12800 |
| C# | `All_Single` | 18300 | 174600 | 156300 | 29067.5 | 20500 |
| C++ | `Half_Boundary` | 28900 | 52800 | 23900 | 33468 | 33200 |
| C# | `Half_Boundary` | 25500 | 70800 | 45300 | 29057 | 27100 |
| C++ | `Half_Negative` | 28800 | 79600 | 50800 | 34263 | 33800 |
| C# | `Half_Negative` | 26800 | 58700 | 31900 | 29035 | 27800 |
| C++ | `Half_Single` | 28400 | 61800 | 33400 | 33603 | 33300 |
| C# | `Half_Single` | 26800 | 83500 | 56700 | 30807.5 | 28000 |
| C++ | `Low_Boundary` | 32300 | 64000 | 31700 | 36212 | 34600 |
| C# | `Low_Boundary` | 18900 | 29700 | 10800 | 22325.5 | 21500 |
| C++ | `Low_Negative` | 32900 | 51500 | 18600 | 35677.5 | 34800 |
| C# | `Low_Negative` | 18300 | 32600 | 14300 | 20892 | 19300 |
| C++ | `Low_Single` | 32200 | 52000 | 19800 | 35441.5 | 34900 |
| C# | `Low_Single` | 17900 | 29100 | 11200 | 20461 | 19200 |
| C++ | `None_Boundary` | 29900 | 79700 | 49800 | 34600 | 32850 |
| C# | `None_Boundary` | 20200 | 65800 | 45600 | 23998.5 | 24100 |
| C++ | `None_Negative` | 30800 | 59300 | 28500 | 33784 | 32700 |
| C# | `None_Negative` | 20200 | 28600 | 8400 | 22131.5 | 21400 |
| C++ | `None_Single` | 30000 | 45800 | 15800 | 32632.5 | 31900 |
| C# | `None_Single` | 19300 | 32700 | 13400 | 21974.5 | 20900 |

#### Rozmiar danych: 100000 rekordów

| Język | Zestaw | Min [ns] | Max [ns] | Zakres [ns] | Średnia [ns] | Mediana [ns] |
|---|---|---:|---:|---:|---:|---:|
| C++ | `All_Boundary` | 147100 | 532200 | 385100 | 155278.5 | 150600 |
| C# | `All_Boundary` | 248300 | 1136600 | 888300 | 351249.5 | 309950 |
| C++ | `All_Negative` | 145900 | 307100 | 161200 | 156157 | 151200 |
| C# | `All_Negative` | 250600 | 2875800 | 2625200 | 443943 | 373550 |
| C++ | `All_Single` | 147200 | 219400 | 72200 | 155662 | 152250 |
| C# | `All_Single` | 253800 | 1892800 | 1639000 | 387332 | 334650 |
| C++ | `Half_Boundary` | 426000 | 729400 | 303400 | 447008 | 434300 |
| C# | `Half_Boundary` | 358200 | 1236900 | 878700 | 428589 | 403750 |
| C++ | `Half_Negative` | 433100 | 546400 | 113300 | 449902.5 | 444500 |
| C# | `Half_Negative` | 369500 | 1011700 | 642200 | 432064 | 406600 |
| C++ | `Half_Single` | 429500 | 577700 | 148200 | 451565 | 439450 |
| C# | `Half_Single` | 382200 | 1696500 | 1314300 | 454601 | 424650 |
| C++ | `Low_Boundary` | 398400 | 503800 | 105400 | 432998.5 | 424600 |
| C# | `Low_Boundary` | 274300 | 370300 | 96000 | 287341.5 | 280650 |
| C++ | `Low_Negative` | 398500 | 546300 | 147800 | 442028.5 | 428200 |
| C# | `Low_Negative` | 274300 | 402500 | 128200 | 290403.5 | 279900 |
| C++ | `Low_Single` | 398000 | 539000 | 141000 | 433784.5 | 423900 |
| C# | `Low_Single` | 275000 | 1222600 | 947600 | 296445 | 280000 |
| C++ | `None_Boundary` | 394100 | 512700 | 118600 | 416218 | 412150 |
| C# | `None_Boundary` | 266600 | 309000 | 42400 | 272235.5 | 269850 |
| C++ | `None_Negative` | 396300 | 495100 | 98800 | 413941.5 | 411250 |
| C# | `None_Negative` | 266600 | 313000 | 46400 | 275230.5 | 270300 |
| C++ | `None_Single` | 396000 | 476700 | 80700 | 417355 | 413700 |
| C# | `None_Single` | 266500 | 300800 | 34300 | 271108.5 | 269600 |

### 5.2. Analiza kwartylowa i rozstęp międzykwartylowy (IQR)

Kwartyle Q1, Q2 i Q3 oraz rozstęp międzykwartylowy obliczono na podstawie uporządkowanych pomiarów, stosując interpolację liniową.

#### Rozmiar danych: 1000 rekordów

| Język | Zestaw | Q1 (25%) [ns] | Q2 (50%) [ns] | Q3 (75%) [ns] | IQR [ns] |
|---|---|---:|---:|---:|---:|
| C++ | `All_Boundary` | 2800 | 2800 | 2900 | 100 |
| C# | `All_Boundary` | 1900 | 2000 | 2100 | 200 |
| C++ | `All_Negative` | 2800 | 2800 | 2900 | 100 |
| C# | `All_Negative` | 1500 | 1600 | 1700 | 200 |
| C++ | `All_Single` | 2800 | 2800 | 2900 | 100 |
| C# | `All_Single` | 1500 | 1600 | 1600 | 100 |
| C++ | `Half_Boundary` | 2700 | 2700 | 2800 | 100 |
| C# | `Half_Boundary` | 2900 | 3200 | 3800 | 900 |
| C++ | `Half_Negative` | 2700 | 2700 | 2800 | 100 |
| C# | `Half_Negative` | 3000 | 3100 | 3600 | 600 |
| C++ | `Half_Single` | 2700 | 2800 | 2800 | 100 |
| C# | `Half_Single` | 1100 | 1200 | 1300 | 200 |
| C++ | `Low_Boundary` | 1500 | 1600 | 1700 | 200 |
| C# | `Low_Boundary` | 500 | 600 | 600 | 100 |
| C++ | `Low_Negative` | 1500 | 1600 | 1600 | 100 |
| C# | `Low_Negative` | 500 | 600 | 600 | 100 |
| C++ | `Low_Single` | 1500 | 1600 | 1600 | 100 |
| C# | `Low_Single` | 500 | 600 | 600 | 100 |
| C++ | `None_Boundary` | 1200 | 1200 | 1300 | 100 |
| C# | `None_Boundary` | 500 | 500 | 500 | 0 |
| C++ | `None_Negative` | 1200 | 1200 | 1200 | 0 |
| C# | `None_Negative` | 500 | 600 | 600 | 100 |
| C++ | `None_Single` | 1300 | 1300 | 1400 | 100 |
| C# | `None_Single` | 500 | 500 | 500 | 0 |

#### Rozmiar danych: 10000 rekordów

| Język | Zestaw | Q1 (25%) [ns] | Q2 (50%) [ns] | Q3 (75%) [ns] | IQR [ns] |
|---|---|---:|---:|---:|---:|
| C++ | `All_Boundary` | 12900 | 13100 | 13300 | 400 |
| C# | `All_Boundary` | 20700 | 21500 | 26325 | 5625 |
| C++ | `All_Negative` | 13000 | 13300 | 13825 | 825 |
| C# | `All_Negative` | 19600 | 20900 | 23500 | 3900 |
| C++ | `All_Single` | 12700 | 12800 | 13100 | 400 |
| C# | `All_Single` | 19300 | 20500 | 23575 | 4275 |
| C++ | `Half_Boundary` | 30775 | 33200 | 35000 | 4225 |
| C# | `Half_Boundary` | 26100 | 27100 | 29925 | 3825 |
| C++ | `Half_Negative` | 31600 | 33800 | 35425 | 3825 |
| C# | `Half_Negative` | 27300 | 27800 | 28925 | 1625 |
| C++ | `Half_Single` | 31375 | 33300 | 35225 | 3850 |
| C# | `Half_Single` | 27600 | 28000 | 32125 | 4525 |
| C++ | `Low_Boundary` | 33600 | 34600 | 36350 | 2750 |
| C# | `Low_Boundary` | 20500 | 21500 | 24400 | 3900 |
| C++ | `Low_Negative` | 34000 | 34800 | 36625 | 2625 |
| C# | `Low_Negative` | 18800 | 19300 | 22475 | 3675 |
| C++ | `Low_Single` | 33900 | 34900 | 36025 | 2125 |
| C# | `Low_Single` | 18400 | 19200 | 22050 | 3650 |
| C++ | `None_Boundary` | 31275 | 32850 | 37125 | 5850 |
| C# | `None_Boundary` | 21600 | 24100 | 24725 | 3125 |
| C++ | `None_Negative` | 31775 | 32700 | 34925 | 3150 |
| C# | `None_Negative` | 21100 | 21400 | 22675 | 1575 |
| C++ | `None_Single` | 31200 | 31900 | 33400 | 2200 |
| C# | `None_Single` | 20400 | 20900 | 23500 | 3100 |

#### Rozmiar danych: 100000 rekordów

| Język | Zestaw | Q1 (25%) [ns] | Q2 (50%) [ns] | Q3 (75%) [ns] | IQR [ns] |
|---|---|---:|---:|---:|---:|
| C++ | `All_Boundary` | 149000 | 150600 | 153125 | 4125 |
| C# | `All_Boundary` | 302100 | 309950 | 326375 | 24275 |
| C++ | `All_Negative` | 149600 | 151200 | 154800 | 5200 |
| C# | `All_Negative` | 302625 | 373550 | 426200 | 123575 |
| C++ | `All_Single` | 150550 | 152250 | 156925 | 6375 |
| C# | `All_Single` | 309175 | 334650 | 399150 | 89975 |
| C++ | `Half_Boundary` | 431275 | 434300 | 444675 | 13400 |
| C# | `Half_Boundary` | 390800 | 403750 | 419325 | 28525 |
| C++ | `Half_Negative` | 440275 | 444500 | 450275 | 10000 |
| C# | `Half_Negative` | 392575 | 406600 | 427700 | 35125 |
| C++ | `Half_Single` | 436175 | 439450 | 459975 | 23800 |
| C# | `Half_Single` | 402700 | 424650 | 450250 | 47550 |
| C++ | `Low_Boundary` | 417475 | 424600 | 438250 | 20775 |
| C# | `Low_Boundary` | 278475 | 280650 | 287200 | 8725 |
| C++ | `Low_Negative` | 416225 | 428200 | 472200 | 55975 |
| C# | `Low_Negative` | 276900 | 279900 | 303275 | 26375 |
| C++ | `Low_Single` | 415600 | 423900 | 447850 | 32250 |
| C# | `Low_Single` | 277575 | 280000 | 284325 | 6750 |
| C++ | `None_Boundary` | 405675 | 412150 | 419625 | 13950 |
| C# | `None_Boundary` | 268300 | 269850 | 272000 | 3700 |
| C++ | `None_Negative` | 405775 | 411250 | 418150 | 12375 |
| C# | `None_Negative` | 268300 | 270300 | 274350 | 6050 |
| C++ | `None_Single` | 406200 | 413700 | 421825 | 15625 |
| C# | `None_Single` | 268700 | 269600 | 271925 | 3225 |

### 5.3. Analiza wartości odstających

Potencjalne wartości odstające wyznaczono za pomocą reguły Tukeya. Za wartości odstające uznano pomiary mniejsze od dolnej granicy lub większe od górnej granicy, obliczonych według wzorów:

- Dolna granica = Q1 - 1,5 × IQR
- Górna granica = Q3 + 1,5 × IQR

#### 3.1. Podsumowanie

##### Rozmiar danych: 1000 rekordów

| Język | Zestaw | Dolna granica [ns] | Górna granica [ns] | Liczba odstających |
|---|---|---:|---:|---:|
| C++ | `All_Boundary` | 2650 | 3050 | 23 |
| C# | `All_Boundary` | 1600 | 2400 | 7 |
| C++ | `All_Negative` | 2650 | 3050 | 22 |
| C# | `All_Negative` | 1200 | 2000 | 5 |
| C++ | `All_Single` | 2650 | 3050 | 22 |
| C# | `All_Single` | 1350 | 1750 | 8 |
| C++ | `Half_Boundary` | 2550 | 2950 | 18 |
| C# | `Half_Boundary` | 1550 | 5150 | 20 |
| C++ | `Half_Negative` | 2550 | 2950 | 20 |
| C# | `Half_Negative` | 2100 | 4500 | 24 |
| C++ | `Half_Single` | 2550 | 2950 | 19 |
| C# | `Half_Single` | 800 | 1600 | 6 |
| C++ | `Low_Boundary` | 1200 | 2000 | 18 |
| C# | `Low_Boundary` | 350 | 750 | 12 |
| C++ | `Low_Negative` | 1350 | 1750 | 23 |
| C# | `Low_Negative` | 350 | 750 | 10 |
| C++ | `Low_Single` | 1350 | 1750 | 19 |
| C# | `Low_Single` | 350 | 750 | 11 |
| C++ | `None_Boundary` | 1050 | 1450 | 8 |
| C# | `None_Boundary` | 500 | 500 | 32 |
| C++ | `None_Negative` | 1200 | 1200 | 29 |
| C# | `None_Negative` | 350 | 750 | 5 |
| C++ | `None_Single` | 1150 | 1550 | 11 |
| C# | `None_Single` | 500 | 500 | 14 |

##### Rozmiar danych: 10000 rekordów

| Język | Zestaw | Dolna granica [ns] | Górna granica [ns] | Liczba odstających |
|---|---|---:|---:|---:|
| C++ | `All_Boundary` | 12300 | 13900 | 5 |
| C# | `All_Boundary` | 12262.5 | 34762.5 | 36 |
| C++ | `All_Negative` | 11762.5 | 15062.5 | 25 |
| C# | `All_Negative` | 13750 | 29350 | 29 |
| C++ | `All_Single` | 12100 | 13700 | 18 |
| C# | `All_Single` | 12887.5 | 29987.5 | 35 |
| C++ | `Half_Boundary` | 24437.5 | 41337.5 | 7 |
| C# | `Half_Boundary` | 20362.5 | 35662.5 | 12 |
| C++ | `Half_Negative` | 25862.5 | 41162.5 | 8 |
| C# | `Half_Negative` | 24862.5 | 31362.5 | 17 |
| C++ | `Half_Single` | 25600 | 41000 | 5 |
| C# | `Half_Single` | 20812.5 | 38912.5 | 10 |
| C++ | `Low_Boundary` | 29475 | 40475 | 31 |
| C# | `Low_Boundary` | 14650 | 30250 | 0 |
| C++ | `Low_Negative` | 30062.5 | 40562.5 | 9 |
| C# | `Low_Negative` | 13287.5 | 27987.5 | 11 |
| C++ | `Low_Single` | 30712.5 | 39212.5 | 13 |
| C# | `Low_Single` | 12925 | 27525 | 2 |
| C++ | `None_Boundary` | 22500 | 45900 | 2 |
| C# | `None_Boundary` | 16912.5 | 29412.5 | 4 |
| C++ | `None_Negative` | 27050 | 39650 | 7 |
| C# | `None_Negative` | 18737.5 | 25037.5 | 21 |
| C++ | `None_Single` | 27900 | 36700 | 12 |
| C# | `None_Single` | 15750 | 28150 | 7 |

##### Rozmiar danych: 100000 rekordów

| Język | Zestaw | Dolna granica [ns] | Górna granica [ns] | Liczba odstających |
|---|---|---:|---:|---:|
| C++ | `All_Boundary` | 142812.5 | 159312.5 | 25 |
| C# | `All_Boundary` | 265687.5 | 362787.5 | 30 |
| C++ | `All_Negative` | 141800 | 162600 | 34 |
| C# | `All_Negative` | 117262.5 | 611562.5 | 13 |
| C++ | `All_Single` | 140987.5 | 166487.5 | 18 |
| C# | `All_Single` | 174212.5 | 534112.5 | 14 |
| C++ | `Half_Boundary` | 411175 | 464775 | 29 |
| C# | `Half_Boundary` | 348012.5 | 462112.5 | 17 |
| C++ | `Half_Negative` | 425275 | 465275 | 29 |
| C# | `Half_Negative` | 339887.5 | 480387.5 | 20 |
| C++ | `Half_Single` | 400475 | 495675 | 19 |
| C# | `Half_Single` | 331375 | 521575 | 11 |
| C++ | `Low_Boundary` | 386312.5 | 469412.5 | 28 |
| C# | `Low_Boundary` | 265387.5 | 300287.5 | 28 |
| C++ | `Low_Negative` | 332262.5 | 556162.5 | 0 |
| C# | `Low_Negative` | 237337.5 | 342837.5 | 4 |
| C++ | `Low_Single` | 367225 | 496225 | 5 |
| C# | `Low_Single` | 267450 | 294450 | 33 |
| C++ | `None_Boundary` | 384750 | 440550 | 14 |
| C# | `None_Boundary` | 262750 | 277550 | 24 |
| C++ | `None_Negative` | 387212.5 | 436712.5 | 11 |
| C# | `None_Negative` | 259225 | 283425 | 30 |
| C++ | `None_Single` | 382762.5 | 445262.5 | 17 |
| C# | `None_Single` | 263862.5 | 276762.5 | 15 |

### 5.4. Porównanie median czasu wykonania C++ i C#

Porównanie wykonano na podstawie median czasu wykonania obu implementacji. Różnicę procentową obliczono względem mediany C++ według wzoru:

Zmiana [%] = (mediana C# - mediana C++) / mediana C++ × 100%

Wartość dodatnia oznacza wyższy czas wykonania C#, natomiast wartość ujemna oznacza niższy czas wykonania C# w porównaniu z C++.

#### Rozmiar danych: 1000 rekordów

| Zestaw | Mediana C++ [ns] | Mediana C# [ns] | Zmiana [%] |
|---|---:|---:|---:|
| `All_Boundary` | 2800 | 2000 | -28.6% |
| `All_Negative` | 2800 | 1600 | -42.9% |
| `All_Single` | 2800 | 1600 | -42.9% |
| `Half_Boundary` | 2700 | 3200 | +18.5% |
| `Half_Negative` | 2700 | 3100 | +14.8% |
| `Half_Single` | 2800 | 1200 | -57.1% |
| `Low_Boundary` | 1600 | 600 | -62.5% |
| `Low_Negative` | 1600 | 600 | -62.5% |
| `Low_Single` | 1600 | 600 | -62.5% |
| `None_Boundary` | 1200 | 500 | -58.3% |
| `None_Negative` | 1200 | 600 | -50.0% |
| `None_Single` | 1300 | 500 | -61.5% |

#### Rozmiar danych: 10000 rekordów

| Zestaw | Mediana C++ [ns] | Mediana C# [ns] | Zmiana [%] |
|---|---:|---:|---:|
| `All_Boundary` | 13100 | 21500 | +64.1% |
| `All_Negative` | 13300 | 20900 | +57.1% |
| `All_Single` | 12800 | 20500 | +60.2% |
| `Half_Boundary` | 33200 | 27100 | -18.4% |
| `Half_Negative` | 33800 | 27800 | -17.8% |
| `Half_Single` | 33300 | 28000 | -15.9% |
| `Low_Boundary` | 34600 | 21500 | -37.9% |
| `Low_Negative` | 34800 | 19300 | -44.5% |
| `Low_Single` | 34900 | 19200 | -45.0% |
| `None_Boundary` | 32850 | 24100 | -26.6% |
| `None_Negative` | 32700 | 21400 | -34.6% |
| `None_Single` | 31900 | 20900 | -34.5% |

#### Rozmiar danych: 100000 rekordów

| Zestaw | Mediana C++ [ns] | Mediana C# [ns] | Zmiana [%] |
|---|---:|---:|---:|
| `All_Boundary` | 150600 | 309950 | +105.8% |
| `All_Negative` | 151200 | 373550 | +147.1% |
| `All_Single` | 152250 | 334650 | +119.8% |
| `Half_Boundary` | 434300 | 403750 | -7.0% |
| `Half_Negative` | 444500 | 406600 | -8.5% |
| `Half_Single` | 439450 | 424650 | -3.4% |
| `Low_Boundary` | 424600 | 280650 | -33.9% |
| `Low_Negative` | 428200 | 279900 | -34.6% |
| `Low_Single` | 423900 | 280000 | -33.9% |
| `None_Boundary` | 412150 | 269850 | -34.5% |
| `None_Negative` | 411250 | 270300 | -34.3% |
| `None_Single` | 413700 | 269600 | -34.8% |

## 6. Wnioski

### 6.1. Ogólne porównanie wydajności

Przeanalizowano **36 porównań** median czasu wykonania obu implementacji. C++ uzyskał niższą medianę w **8 przypadkach (22.22%)**, a C# w **28 przypadkach (77.78%)**. W 0 przypadkach mediany były równe.

W badanych warunkach implementacja C# uzyskała niższe mediany w większej liczbie przypadków. Oznacza to, że hipoteza badawcza H1, zakładająca przewagę C++, nie została potwierdzona przez uzyskane wyniki.

### 6.2. Wpływ rozmiaru danych na wyniki

**1 000 rekordów:** C++ uzyskał niższą medianę w 2 przypadkach, C# w 10 przypadkach, a w 0 przypadkach wyniki były równe. Średnia zmiana mediany C# względem C++ wyniosła **-41.29%**.

**10 000 rekordów:** C++ uzyskał niższą medianę w 3 przypadkach, C# w 9 przypadkach, a w 0 przypadkach wyniki były równe. Średnia zmiana mediany C# względem C++ wyniosła **-7.81%**.

**100 000 rekordów:** C++ uzyskał niższą medianę w 3 przypadkach, C# w 9 przypadkach, a w 0 przypadkach wyniki były równe. Średnia zmiana mediany C# względem C++ wyniosła **+12.30%**.

### 8.3. Wielkość różnic czasowych

Średnia zmiana procentowa mediany C# względem C++ wyniosła **-12.26%**, a mediana tych zmian wyniosła **-34.11%**. 
Wartości ujemne oznaczają krótszy czas wykonania C#, natomiast dodatnie oznaczają krótszy czas wykonania C++.

Największą bezwzględną różnicę odnotowano dla zestawu `All_Negative` przy rozmiarze 100000 rekordów. Zmiana wyniosła **+147.06%** na korzyść C++.

### 6.4. Skalowanie czasu wykonania

Przy zwiększeniu liczby rekordów z 1 000 do 100 000 mediana czasów wykonania C++ wzrosła około **194.79 razy**.

Przy zwiększeniu liczby rekordów z 1 000 do 100 000 mediana czasów wykonania C# wzrosła około **328.11 razy**.

W analizowanym zakresie względny wzrost mediany czasu wykonania był większy dla C#.

### 6.5. Stabilność pomiarów

Mediana wartości IQR dla implementacji C++ wyniosła **2687.5 ns**.

Mediana wartości IQR dla implementacji C# wyniosła **3662.5 ns**.

Niższa mediana IQR dla C++ wskazuje na mniejszy bezwzględny rozrzut czasów pomiarów w analizowanych zestawach.

### 6.6. Analiza wartości odstających

W implementacji C++ wykryto **603 potencjalnych wartości odstających**.

W implementacji C# wykryto **577 potencjalnych wartości odstających**.

Wartości odstające nie zostały usunięte z analizy. Pozostawiono je w zbiorze pomiarów, aby zachować pełny obraz uzyskanych wyników. Ich obecność może być związana między innymi z chwilowym obciążeniem systemu lub innymi zakłóceniami środowiska.

### 6.7. Końcowa ocena eksperymentu

Na podstawie przeprowadzonego eksperymentu można stwierdzić, że wydajność obu implementacji zależy od badanego wariantu danych. Sama nazwa języka programowania nie wystarcza do jednoznacznego przewidzenia czasu wykonania algorytmu.

## 7. Wykresy porównujące mediany czasu wykonania

Wykresy przedstawiają porównanie median czasu wykonania implementacji C++ i C# dla poszczególnych zestawów testowych. Oś pozioma przedstawia liczbę rekordów, natomiast oś pionowa medianę czasu wykonania w nanosekundach.

#### Zestaw: `All_Boundary`

![Porównanie median dla zestawu All_Boundary](images/All_Boundary.png)

#### Zestaw: `All_Negative`

![Porównanie median dla zestawu All_Negative](images/All_Negative.png)

#### Zestaw: `All_Single`

![Porównanie median dla zestawu All_Single](images/All_Single.png)

#### Zestaw: `Half_Boundary`

![Porównanie median dla zestawu Half_Boundary](images/Half_Boundary.png)

#### Zestaw: `Half_Negative`

![Porównanie median dla zestawu Half_Negative](images/Half_Negative.png)

#### Zestaw: `Half_Single`

![Porównanie median dla zestawu Half_Single](images/Half_Single.png)

#### Zestaw: `Low_Boundary`

![Porównanie median dla zestawu Low_Boundary](images/Low_Boundary.png)

#### Zestaw: `Low_Negative`

![Porównanie median dla zestawu Low_Negative](images/Low_Negative.png)

#### Zestaw: `Low_Single`

![Porównanie median dla zestawu Low_Single](images/Low_Single.png)

#### Zestaw: `None_Boundary`

![Porównanie median dla zestawu None_Boundary](images/None_Boundary.png)

#### Zestaw: `None_Negative`

![Porównanie median dla zestawu None_Negative](images/None_Negative.png)

#### Zestaw: `None_Single`

![Porównanie median dla zestawu None_Single](images/None_Single.png)

## 8. Wykorzystanie narzędzi AI

Podczas realizacji projektu wykorzystano narzędzia sztucznej inteligencji jako wsparcie w analizie wymagań, weryfikacji projektu, implementacji, przygotowywaniu dokumentacji oraz analizie wyników. AI pełniło funkcję pomocniczą – nie zastępowało pracy członków zespołu ani podejmowanych przez nich decyzji projektowych.

### 8.1. Analiza wymagań

Narzędzia AI wykorzystano do wstępnej analizy dokumentacji zadania dostarczonej w formacie PDF. Na jej podstawie przygotowano uporządkowaną listę wymagań funkcjonalnych, technicznych i organizacyjnych, które należało uwzględnić podczas realizacji projektu.

Przygotowana lista stanowiła punkt odniesienia podczas dalszych prac. Jej zgodność z oryginalną dokumentacją była sprawdzana przez członków zespołu.

### 8.2. Analiza projektu i wstępna weryfikacja

AI wykorzystywano do analizy istniejącego kodu źródłowego pod kątem zgodności z wymaganiami zadania. Pomagało to identyfikować potencjalne braki, niespójności oraz obszary wymagające dodatkowych testów.

W przypadku zgłaszania problemów wymagano wskazania konkretnych plików, fragmentów kodu i miejsc występowania opisywanych elementów. Odpowiedzi powinny zawierać odnośniki do analizowanych fragmentów, co ułatwiało samodzielne sprawdzenie przedstawionych informacji.

Sugestie AI były weryfikowane bezpośrednio w kodzie oraz podczas uruchamiania odpowiednich testów.

### 8.3. Wsparcie podczas implementacji

AI wykorzystywano jako pomoc podczas tworzenia i modyfikowania kodu, w szczególności przy:

- opracowywaniu funkcji pomocniczych i fragmentów kodu,

- analizowaniu błędów kompilacji i problemów występujących podczas uruchamiania programów,

- przygotowywaniu skryptów automatyzujących przebieg eksperymentu,

- tworzeniu programu analizującego wyniki i generującego raport Markdown.

Podczas generowania kodu określano szczegółowe wymagania dotyczące jego działania, struktury danych, nazw kolumn, nagłówków raportu, sposobu obliczania statystyk oraz formatu wyników.

Wygenerowane rozwiązania były analizowane, dostosowywane do istniejącego kodu i sprawdzane przez członków zespołu. Ostateczne decyzje dotyczące ich zastosowania należały do autorów projektu.

### 8.4. Przygotowywanie dokumentacji technicznej

Po zakończeniu prac nad poszczególnymi elementami projektu AI wykorzystywano do przygotowywania dokumentacji technicznej. Analiza gotowego kodu pozwalała opracować opisy jego działania, zastosowanych rozwiązań, parametrów wejściowych i wyjściowych oraz zależności między poszczególnymi elementami.

Dokumentacja była przygotowywana przede wszystkim z myślą o drugim członku zespołu, aby ułatwić mu zrozumienie kodu, dalszy rozwój projektu i współpracę przy kolejnych etapach realizacji.

Każdy przygotowany dokument był następnie czytany i porównywany z rzeczywistą implementacją. Sprawdzano zgodność nazw, parametrów, ścieżek plików, sposobu działania funkcji i opisywanych zależności. W przypadku wykrycia rozbieżności dokumentację poprawiano.

### 8.5. Weryfikacja treści generowanych przez AI

Aby ograniczyć ryzyko wystąpienia nieprawdziwych informacji, błędów i tzw. halucynacji, zastosowano następujące zasady:

- wymagano wskazywania konkretnych fragmentów kodu i pdf będących podstawą analizy,

- sprawdzano proponowane zmiany bezpośrednio w plikach projektu,

- wygenerowany kod uruchamiano i weryfikowano za pomocą testów,

- dokumentację porównywano z aktualną implementacją,

- wartości liczbowe w raporcie pochodziły z automatycznej analizy surowych danych,
### 8.6. Rola AI w projekcie

Wykorzystanie AI pozwoliło usprawnić analizę dokumentacji, ograniczyć czas potrzebny na przygotowywanie materiałów technicznych, szybciej identyfikować potencjalne problemy oraz ułatwić współpracę pomiędzy członkami zespołu.

Narzędzia te stanowiły wsparcie na poszczególnych etapach realizacji projektu, jednak odpowiedzialność za projektowanie rozwiązań, podejmowanie decyzji, weryfikację poprawności i końcowy kształt oprogramowania pozostawała po stronie członków zespołu.

