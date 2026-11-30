1. Napisany w języku c++ w standardzie ISO C++20 (/std:c++20)
2. Generowane dane składają się z rekordów w formacie: (ID, value)
3. Generator przygotowuje łącznie 36 wariantów danych, uwzględniając:
- 3 rozmiary zbiorów: 1 000, 10 000 i 100 000 rekordów.
- 4 warianty liczby rekordów spełniających warunek (`match_ratios`):
0% (None) – żaden rekord nie spełnia warunku.
1% (Low) – 1% rekordów spełnia warunek.
50% (Half) – połowa rekordów spełnia warunek.
100% (All) – wszystkie rekordy spełniają warunek.
- 3 rodzaje przedziałów (`IntervalType`): 
  
  **Boundary** – przedział uwzględniający wartości graniczne. Dane testowe zawierają wartości równe dolnej i górnej granicy przedziału, wartości znajdujące się pomiędzy nimi oraz wartości spoza przedziału.
  
  **Negative** – przedział obejmujący liczby ujemne. Pozwala sprawdzić poprawność wyszukiwania w przypadku wartości ujemnych, zarówno znajdujących się wewnątrz, jak i poza przedziałem.
  
  ***Single** – przedział jednoelementowy, w którym dolna i górna granica są sobie równe, np. [5, 5]. W takim przypadku pasują wyłącznie rekordy, których wartość jest dokładnie równa tej liczbie.

Każdy typ przedziału (`IntervalType`) ma przypisane stałe wartości dolnej (`min`) i górnej (`max`) granicy. Wartości te zostały ustalone na potrzeby przygotowania zestawów testowych, ponieważ polecenie nie narzuca konkretnych granic. Aby uwzględnić również przypadki graniczne, program podczas generowania danych ustawia pierwszy rekord z wartością równą dolnej granicy przedziału, a drugi rekord z wartością równą górnej granicy.
|Typ przedziału|min|max|
|:--|--:|--:|
|Boundary|1|100|
|Negative|-100|-1|
|Single|5|5|
Rekordy, które mają mieć wartość poza przedziałem, są losowane z przedziału -10000 do 10000. Wylosowane wartości znajdujące się wewnątrz przedziału są odrzucane i losowane ponownie. Po wylosowaniu wszystkich rekordów zostają mieszane funkcją `shuffle`.
  
Do przechowywania pojedynczego rekordu wykorzystano strukturę Record, zdefiniowaną w osobnym pliku nagłówkowym `Record.h`.
Każdy rekord składa się z dwóch pól:
- `id` – unikalny identyfikator rekordu.
- `value` – wartość liczbowa wykorzystywana podczas wyszukiwania.

4. Generowanie losowych danych
Do generowania danych wykorzystywany jest generator liczb pseudolosowych `std::mt19937`.
Generator inicjalizowany jest za pomocą stałej wartości początkowej (`seed`). Dzięki temu każde uruchomienie programu pozwala uzyskać powtarzalne wyniki.

5. Fingerprint danych
W celu sprawdzenia poprawności wygenerowanych danych zastosowano mechanizm fingerprint (odcisku danych). Pozwala wykryć przypadkowe zmiany w danych, np. usunięcie rekordu, zmianę jego wartości lub zmianę kolejności rekordów.

Fingerprint obliczany jest poprzez wykonywanie operacji XOR (^) kolejno na identyfikatorze id i wartości value każdego rekordu, a następnie mnożenie otrzymanej wartości przez stałą 1099511628211ULL

Po wygenerowaniu wszystkich zestawów danych dla danego rozmiaru obliczany jest jeden fingerprint obejmujący wszystkie rekordy z danego pliku. Wyniki zapisywane są w pliku `manifest.txt`, który zawiera nazwę pliku z danymi oraz odpowiadającą mu wartość fingerprintu.