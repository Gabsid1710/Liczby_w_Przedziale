# Dokumentacja programu DataAnalyzer

## 1. Informacje techniczne

- **Język programowania:** Python 3.14.0
- **Wykorzystane biblioteki:** `csv`, `collections.defaultdict`, `datetime`, `pathlib.Path`, `statistics.mean`, `statistics.median`, `matplotlib.pyplot`.

Wszystkie wykorzystane biblioteki należą do standardowej biblioteki Pythona i nie wymagają instalowania dodatkowych pakietów.

## 2. Cel programu

Program DataAnalyzer służy do analizy wyników pomiarów czasu wykonania implementacji napisanych w językach C++ i C#. Na podstawie danych zapisanych w plikach CSV program oblicza statystyki opisowe, wykrywa wartości odstające oraz porównuje wydajność obu implementacji. Wyniki analizy zapisywane są w postaci raportu Markdown (`raport.md`).

## 3. Wczytywanie i grupowanie danych

Program odczytuje wyniki pomiarów z plików `times_cpp.csv` oraz `times_cs.csv`.

Każdy rekord zawiera następujące informacje:
- `lang` – język programowania (`cpp` lub `cs`),
- `size` – liczba rekordów w analizowanym zbiorze danych,
- `dataset` – nazwa zestawu testowego,
- `rep` – numer powtórzenia pomiaru,
- `time_ns` – zmierzony czas wykonania w nanosekundach.

Odczytane wyniki są grupowane według języka programowania, rozmiaru danych i zestawu testowego. Dzięki temu każdy zestaw pomiarów może zostać przeanalizowany niezależnie.

## 4. Analiza statystyczna

Dla każdej grupy pomiarów program oblicza podstawowe statystyki opisowe:

- **Minimum** – najkrótszy zarejestrowany czas wykonania.
- **Maksimum** – najdłuższy zarejestrowany czas wykonania.
- **Rozstęp** – różnica między maksymalnym i minimalnym czasem.
- **Średnia arytmetyczna** – suma wszystkich czasów podzielona przez liczbę pomiarów.
- **Mediana** – środkowa wartość uporządkowanego zbioru pomiarów. W przypadku parzystej liczby wyników jest średnią dwóch środkowych wartości.

Następnie obliczane są kwartyle:
- **Q1** – pierwszy kwartyl, odpowiadający 25% uporządkowanych wyników.
- **Q2** – drugi kwartyl, czyli mediana.
- **Q3** – trzeci kwartyl, odpowiadający 75% uporządkowanych wyników.
- **IQR** – rozstęp międzykwartylowy, obliczany jako różnica Q3 i Q1.

Kwartyle wyznaczane są metodą interpolacji liniowej. Pozwala ona obliczyć ich wartości również wtedy, gdy odpowiednia pozycja nie odpowiada dokładnie indeksowi istniejącego pomiaru.

## 5. Wykrywanie wartości odstających

Do wykrywania wartości odstających wykorzystywana jest metoda Tukeya oparta na rozstępie międzykwartylowym (IQR).

Program wyznacza dolną i górną granicę:

- Dolna granica: `Q1 - 1.5 × IQR`
- Górna granica: `Q3 + 1.5 × IQR`

Wyniki znajdujące się poniżej dolnej granicy lub powyżej górnej granicy są oznaczane jako wartości odstające. W raporcie przedstawia liczbę wykrytych wartości odstających dla każdej grupy danych.

## 6. Porównanie wydajności C++ i C#

Program porównuje mediany czasu wykonania obu implementacji dla tych samych zestawów testowych i rozmiarów danych.

Różnica procentowa obliczana jest względem mediany C++ według wzoru:

`Zmiana [%] = (mediana C# - mediana C++) / mediana C++ × 100%`

Interpretacja wyniku:
- Wartość dodatnia oznacza, że C# uzyskał wyższą medianę czasu wykonania, czyli był wolniejszy.
- Wartość ujemna oznacza, że C# uzyskał niższą medianę czasu wykonania, czyli był szybszy.
- Wartość równa 0% oznacza identyczne mediany.

Na podstawie wszystkich przeprowadzonych porównań program określa, w ilu przypadkach szybsza była implementacja C++, w ilu C#, a w ilu obie uzyskały taką samą medianę. Na tej podstawie generowany jest końcowy wniosek.

## 7. Wykresy porównujące mediany czasu wykonania

Program automatycznie generuje wykresy liniowe przedstawiające porównanie median czasu wykonania implementacji C++ i C#.

Dla każdego zestawu testowego tworzony jest osobny wykres, co daje łącznie 12 wykresów. Dzięki takiemu podziałowi można analizować wyniki poszczególnych kategorii niezależnie.

Każdy wykres zawiera:
- **Oś X** – liczbę rekordów w zbiorze danych (1000, 10000 i 100000).
- **Oś Y** – medianę czasu wykonania w nanosekundach.
- **Linię C++** – mediany czasu wykonania implementacji C++.
- **Linię C#** – mediany czasu wykonania implementacji C#.

Wykresy pozwalają ocenić, jak zmienia się czas wykonania wraz ze wzrostem liczby rekordów oraz porównać wydajność obu implementacji. Niższa wartość na osi Y oznacza krótszy czas wykonania.

Do generowania wykresów wykorzystywana jest biblioteka `matplotlib`. Każdy wykres zapisywany jest w formacie PNG w osobnym folderze `images`. Nazwa pliku odpowiada nazwie analizowanego zestawu testowego, np. `All_Boundary.png`.

Wygenerowane obrazy są automatycznie umieszczane w raporcie Markdown za pomocą odwołań do plików graficznych. Folder `images` musi znajdować się w tym samym katalogu co raport, aby odwołania do wykresów działały prawidłowo.

## 8. Generowanie raportu

Wyniki analizy zapisywane są do pliku `raport.md`. Raport zawiera następujące sekcje:

1. **Podstawowe statystyki czasowe** – minimum, maksimum, rozstęp, średnia i mediana dla poszczególnych grup pomiarów.
2. **Analiza kwartylowa i rozstęp międzykwartylowy (IQR)** – wartości Q1, Q2, Q3 oraz rozstęp międzykwartylowy.
3. **Analiza wartości odstających** – wyznaczone granice oraz liczba wykrytych wartości odstających.
4. **Porównanie median czasu wykonania C++ i C#** – zestawienie median, różnice procentowe oraz końcowy wniosek wskazujący, która implementacja częściej uzyskiwała krótszy czas wykonania.
5. **Wykresy porównujące mediany czasu wykonania** - program automatycznie generuje wykresy liniowe przedstawiające porównanie median czasu wykonania implementacji C++ i C#.

Każda sekcja prezentuje wyniki osobno dla poszczególnych rozmiarów danych, co ułatwia porównywanie rezultatów.

Raport jest generowany automatycznie i zapisywany w kodowaniu UTF-8. Jeżeli plik `raport.md` już istnieje, jego poprzednia zawartość zostaje zastąpiona nowymi wynikami analizy.

