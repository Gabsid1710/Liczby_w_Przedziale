# Raport z analizy wydajności benchmarku

**Data analizy:** `2026-12-15 19:17:05`

## 2. Środowisko i wersjonowana konfiguracja hhhh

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

## 5. Rejestr dowodów

| ID | Deklaracja | Dowód źródłowy | Sposób sprawdzenia | Stan |
|---|---|---|---|---|
| D01 | Oba warianty otrzymały dokładnie te same dane wejściowe | `Data/manifest.txt`, `environment_manifest.json`, `integrity_results.json` | Porównanie SHA-256 i fingerprintów | PASS |
### 1. Podstawowe statystyki czasowe

Min, max, zakres, średnia arytmetyczna i mediana.

#### Rozmiar danych: 1000 rekordów

| Język | Zestaw | Min [ns] | Max [ns] | Zakres [ns] | Średnia [ns] | Mediana [ns] |
|---|---|---:|---:|---:|---:|---:|
| C++ | `All_Boundary` | 2800 | 3900 | 1100 | 2921 | 2900 |
| C# | `All_Boundary` | 3000 | 739500 | 736500 | 7711 | 3800 |
| C++ | `All_Negative` | 2800 | 4800 | 2000 | 2998 | 2900 |
| C# | `All_Negative` | 3400 | 10400 | 7000 | 5426.5 | 5300 |
| C++ | `All_Single` | 2800 | 4200 | 1400 | 2923 | 2900 |
| C# | `All_Single` | 3400 | 344700 | 341300 | 5906 | 3800 |
| C++ | `Half_Boundary` | 2700 | 15300 | 12600 | 2972.5 | 2800 |
| C# | `Half_Boundary` | 3100 | 482100 | 479000 | 7693 | 5150 |
| C++ | `Half_Negative` | 2800 | 7600 | 4800 | 2923 | 2900 |
| C# | `Half_Negative` | 1800 | 1030800 | 1029000 | 9945.5 | 4400 |
| C++ | `Half_Single` | 2700 | 7100 | 4400 | 2856.5 | 2800 |
| C# | `Half_Single` | 1900 | 33561000 | 33559100 | 170361 | 2100 |
| C++ | `Low_Boundary` | 1500 | 7600 | 6100 | 1794.5 | 1600 |
| C# | `Low_Boundary` | 600 | 5500 | 4900 | 876.5 | 700 |
| C++ | `Low_Negative` | 1500 | 7000 | 5500 | 1716 | 1600 |
| C# | `Low_Negative` | 600 | 10500 | 9900 | 857 | 700 |
| C++ | `Low_Single` | 1500 | 7300 | 5800 | 1659.5 | 1600 |
| C# | `Low_Single` | 600 | 6600 | 6000 | 876.5 | 700 |
| C++ | `None_Boundary` | 1200 | 5100 | 3900 | 1274.5 | 1200 |
| C# | `None_Boundary` | 500 | 19700 | 19200 | 1497 | 600 |
| C++ | `None_Negative` | 1100 | 5000 | 3900 | 1382.5 | 1300 |
| C# | `None_Negative` | 600 | 3900 | 3300 | 686 | 600 |
| C++ | `None_Single` | 1200 | 4800 | 3600 | 1393 | 1300 |
| C# | `None_Single` | 600 | 4000 | 3400 | 683 | 600 |

#### Rozmiar danych: 10000 rekordów

| Język | Zestaw | Min [ns] | Max [ns] | Zakres [ns] | Średnia [ns] | Mediana [ns] |
|---|---|---:|---:|---:|---:|---:|
| C++ | `All_Boundary` | 13900 | 27200 | 13300 | 15320.5 | 15100 |
| C# | `All_Boundary` | 33900 | 243000 | 209100 | 62293.5 | 48400 |
| C++ | `All_Negative` | 14100 | 59900 | 45800 | 15577 | 15100 |
| C# | `All_Negative` | 33500 | 310300 | 276800 | 57711.5 | 44200 |
| C++ | `All_Single` | 14100 | 45500 | 31400 | 15790 | 15100 |
| C# | `All_Single` | 33300 | 271900 | 238600 | 51827 | 39550 |
| C++ | `Half_Boundary` | 34200 | 106400 | 72200 | 45708 | 42150 |
| C# | `Half_Boundary` | 42900 | 150300 | 107400 | 49379.5 | 45700 |
| C++ | `Half_Negative` | 33000 | 66300 | 33300 | 39260.5 | 38900 |
| C# | `Half_Negative` | 41900 | 137400 | 95500 | 48097 | 45500 |
| C++ | `Half_Single` | 32300 | 85200 | 52900 | 39590 | 39300 |
| C# | `Half_Single` | 37600 | 171600 | 134000 | 49430.5 | 47350 |
| C++ | `Low_Boundary` | 32900 | 164300 | 131400 | 41822.5 | 40250 |
| C# | `Low_Boundary` | 16000 | 47500 | 31500 | 19987 | 18500 |
| C++ | `Low_Negative` | 36200 | 269200 | 233000 | 47866 | 43300 |
| C# | `Low_Negative` | 16100 | 42000 | 25900 | 19792 | 17900 |
| C++ | `Low_Single` | 37200 | 74500 | 37300 | 42271.5 | 41300 |
| C# | `Low_Single` | 15900 | 40500 | 24600 | 19532 | 17700 |
| C++ | `None_Boundary` | 31900 | 136500 | 104600 | 40303.5 | 38900 |
| C# | `None_Boundary` | 12800 | 66300 | 53500 | 16395.5 | 14000 |
| C++ | `None_Negative` | 35800 | 78800 | 43000 | 41298 | 40200 |
| C# | `None_Negative` | 13000 | 38900 | 25900 | 15820 | 13900 |
| C++ | `None_Single` | 31600 | 60000 | 28400 | 39513 | 37700 |
| C# | `None_Single` | 12500 | 39200 | 26700 | 15505.5 | 13400 |

#### Rozmiar danych: 100000 rekordów

| Język | Zestaw | Min [ns] | Max [ns] | Zakres [ns] | Średnia [ns] | Mediana [ns] |
|---|---|---:|---:|---:|---:|---:|
| C++ | `All_Boundary` | 152300 | 530200 | 377900 | 169741.5 | 159950 |
| C# | `All_Boundary` | 355500 | 2183100 | 1827600 | 617390 | 507150 |
| C++ | `All_Negative` | 152800 | 252200 | 99400 | 166921.5 | 164150 |
| C# | `All_Negative` | 360300 | 4789200 | 4428900 | 691818.5 | 608950 |
| C++ | `All_Single` | 155400 | 421000 | 265600 | 172300.5 | 167950 |
| C# | `All_Single` | 491500 | 5534600 | 5043100 | 879989.5 | 743950 |
| C++ | `Half_Boundary` | 433600 | 799800 | 366200 | 478589 | 466350 |
| C# | `Half_Boundary` | 573500 | 1729100 | 1155600 | 652343.5 | 610400 |
| C++ | `Half_Negative` | 432500 | 2871100 | 2438600 | 518791 | 464500 |
| C# | `Half_Negative` | 571200 | 1931900 | 1360700 | 879568 | 921950 |
| C++ | `Half_Single` | 457000 | 1561200 | 1104200 | 536019.5 | 494600 |
| C# | `Half_Single` | 576000 | 3260500 | 2684500 | 939893 | 947000 |
| C++ | `Low_Boundary` | 412200 | 656200 | 244000 | 483884.5 | 483150 |
| C# | `Low_Boundary` | 384000 | 978300 | 594300 | 401480 | 392800 |
| C++ | `Low_Negative` | 395800 | 654600 | 258800 | 445654 | 432000 |
| C# | `Low_Negative` | 382500 | 1080600 | 698100 | 398468.5 | 389050 |
| C++ | `Low_Single` | 400500 | 1075000 | 674500 | 475558.5 | 447800 |
| C# | `Low_Single` | 383000 | 412200 | 29200 | 389192 | 387950 |
| C++ | `None_Boundary` | 448600 | 782800 | 334200 | 493450.5 | 471250 |
| C# | `None_Boundary` | 374700 | 492000 | 117300 | 387635 | 383250 |
| C++ | `None_Negative` | 453800 | 699100 | 245300 | 485690 | 473100 |
| C# | `None_Negative` | 374200 | 452600 | 78400 | 382096.5 | 379200 |
| C++ | `None_Single` | 405600 | 628100 | 222500 | 475029 | 473150 |
| C# | `None_Single` | 373900 | 514400 | 140500 | 407579 | 406750 |

### 2. Analiza kwartylowa i rozstęp międzykwartylowy (IQR)

Kwartyle Q1, Q2 i Q3 oraz rozstęp międzykwartylowy obliczono na podstawie uporządkowanych pomiarów, stosując interpolację liniową.

#### Rozmiar danych: 1000 rekordów

| Język | Zestaw | Q1 (25%) [ns] | Q2 (50%) [ns] | Q3 (75%) [ns] | IQR [ns] |
|---|---|---:|---:|---:|---:|
| C++ | `All_Boundary` | 2800 | 2900 | 2900 | 100 |
| C# | `All_Boundary` | 3600 | 3800 | 4300 | 700 |
| C++ | `All_Negative` | 2800 | 2900 | 3000 | 200 |
| C# | `All_Negative` | 4675 | 5300 | 5925 | 1250 |
| C++ | `All_Single` | 2800 | 2900 | 2900 | 100 |
| C# | `All_Single` | 3700 | 3800 | 4100 | 400 |
| C++ | `Half_Boundary` | 2800 | 2800 | 2800 | 0 |
| C# | `Half_Boundary` | 4200 | 5150 | 5900 | 1700 |
| C++ | `Half_Negative` | 2800 | 2900 | 2900 | 100 |
| C# | `Half_Negative` | 4200 | 4400 | 5325 | 1125 |
| C++ | `Half_Single` | 2800 | 2800 | 2800 | 0 |
| C# | `Half_Single` | 2000 | 2100 | 2300 | 300 |
| C++ | `Low_Boundary` | 1600 | 1600 | 1825 | 225 |
| C# | `Low_Boundary` | 700 | 700 | 700 | 0 |
| C++ | `Low_Negative` | 1500 | 1600 | 1700 | 200 |
| C# | `Low_Negative` | 600 | 700 | 700 | 100 |
| C++ | `Low_Single` | 1500 | 1600 | 1600 | 100 |
| C# | `Low_Single` | 600 | 700 | 700 | 100 |
| C++ | `None_Boundary` | 1200 | 1200 | 1300 | 100 |
| C# | `None_Boundary` | 600 | 600 | 700 | 100 |
| C++ | `None_Negative` | 1300 | 1300 | 1325 | 25 |
| C# | `None_Negative` | 600 | 600 | 700 | 100 |
| C++ | `None_Single` | 1300 | 1300 | 1400 | 100 |
| C# | `None_Single` | 600 | 600 | 700 | 100 |

#### Rozmiar danych: 10000 rekordów

| Język | Zestaw | Q1 (25%) [ns] | Q2 (50%) [ns] | Q3 (75%) [ns] | IQR [ns] |
|---|---|---:|---:|---:|---:|
| C++ | `All_Boundary` | 14900 | 15100 | 15500 | 600 |
| C# | `All_Boundary` | 39050 | 48400 | 63025 | 23975 |
| C++ | `All_Negative` | 14900 | 15100 | 15500 | 600 |
| C# | `All_Negative` | 40975 | 44200 | 49325 | 8350 |
| C++ | `All_Single` | 14800 | 15100 | 15600 | 800 |
| C# | `All_Single` | 37600 | 39550 | 48075 | 10475 |
| C++ | `Half_Boundary` | 39000 | 42150 | 52200 | 13200 |
| C# | `Half_Boundary` | 44600 | 45700 | 48300 | 3700 |
| C++ | `Half_Negative` | 36300 | 38900 | 41125 | 4825 |
| C# | `Half_Negative` | 43600 | 45500 | 47400 | 3800 |
| C++ | `Half_Single` | 37275 | 39300 | 41125 | 3850 |
| C# | `Half_Single` | 43475 | 47350 | 49350 | 5875 |
| C++ | `Low_Boundary` | 35475 | 40250 | 43100 | 7625 |
| C# | `Low_Boundary` | 16900 | 18500 | 21000 | 4100 |
| C++ | `Low_Negative` | 40500 | 43300 | 48175 | 7675 |
| C# | `Low_Negative` | 17000 | 17900 | 20300 | 3300 |
| C++ | `Low_Single` | 39275 | 41300 | 44700 | 5425 |
| C# | `Low_Single` | 16900 | 17700 | 19925 | 3025 |
| C++ | `None_Boundary` | 37400 | 38900 | 41100 | 3700 |
| C# | `None_Boundary` | 13200 | 14000 | 16825 | 3625 |
| C++ | `None_Negative` | 39275 | 40200 | 42100 | 2825 |
| C# | `None_Negative` | 13300 | 13900 | 15650 | 2350 |
| C++ | `None_Single` | 36100 | 37700 | 41225 | 5125 |
| C# | `None_Single` | 12700 | 13400 | 15825 | 3125 |

#### Rozmiar danych: 100000 rekordów

| Język | Zestaw | Q1 (25%) [ns] | Q2 (50%) [ns] | Q3 (75%) [ns] | IQR [ns] |
|---|---|---:|---:|---:|---:|
| C++ | `All_Boundary` | 155425 | 159950 | 168450 | 13025 |
| C# | `All_Boundary` | 415350 | 507150 | 714175 | 298825 |
| C++ | `All_Negative` | 162175 | 164150 | 166875 | 4700 |
| C# | `All_Negative` | 554225 | 608950 | 716375 | 162150 |
| C++ | `All_Single` | 158600 | 167950 | 174525 | 15925 |
| C# | `All_Single` | 623750 | 743950 | 853800 | 230050 |
| C++ | `Half_Boundary` | 442100 | 466350 | 504825 | 62725 |
| C# | `Half_Boundary` | 589875 | 610400 | 644000 | 54125 |
| C++ | `Half_Negative` | 449800 | 464500 | 522700 | 72900 |
| C# | `Half_Negative` | 621575 | 921950 | 986650 | 365075 |
| C++ | `Half_Single` | 475600 | 494600 | 520275 | 44675 |
| C# | `Half_Single` | 818450 | 947000 | 1050725 | 232275 |
| C++ | `Low_Boundary` | 450150 | 483150 | 496250 | 46100 |
| C# | `Low_Boundary` | 386800 | 392800 | 408325 | 21525 |
| C++ | `Low_Negative` | 423750 | 432000 | 454025 | 30275 |
| C# | `Low_Negative` | 385575 | 389050 | 393925 | 8350 |
| C++ | `Low_Single` | 427600 | 447800 | 490850 | 63250 |
| C# | `Low_Single` | 385600 | 387950 | 390700 | 5100 |
| C++ | `None_Boundary` | 463300 | 471250 | 489875 | 26575 |
| C# | `None_Boundary` | 379200 | 383250 | 394800 | 15600 |
| C++ | `None_Negative` | 466675 | 473100 | 481925 | 15250 |
| C# | `None_Negative` | 377775 | 379200 | 383375 | 5600 |
| C++ | `None_Single` | 466325 | 473150 | 482500 | 16175 |
| C# | `None_Single` | 381050 | 406750 | 425900 | 44850 |

### 3. Analiza wartości odstających

Potencjalne wartości odstające wyznaczono za pomocą reguły Tukeya. Za wartości odstające uznano pomiary mniejsze od dolnej granicy lub większe od górnej granicy, obliczonych według wzorów:

- Dolna granica = Q1 - 1,5 × IQR
- Górna granica = Q3 + 1,5 × IQR

#### 3.1. Podsumowanie

##### Rozmiar danych: 1000 rekordów

| Język | Zestaw | Dolna granica [ns] | Górna granica [ns] | Liczba odstających |
|---|---|---:|---:|---:|
| C++ | `All_Boundary` | 2650 | 3050 | 28 |
| C# | `All_Boundary` | 2550 | 5350 | 10 |
| C++ | `All_Negative` | 2500 | 3300 | 21 |
| C# | `All_Negative` | 2800 | 7800 | 8 |
| C++ | `All_Single` | 2650 | 3050 | 25 |
| C# | `All_Single` | 3100 | 4700 | 38 |
| C++ | `Half_Boundary` | 2800 | 2800 | 76 |
| C# | `Half_Boundary` | 1650 | 8450 | 11 |
| C++ | `Half_Negative` | 2650 | 3050 | 16 |
| C# | `Half_Negative` | 2512.5 | 7012.5 | 35 |
| C++ | `Half_Single` | 2800 | 2800 | 74 |
| C# | `Half_Single` | 1550 | 2750 | 34 |
| C++ | `Low_Boundary` | 1262.5 | 2162.5 | 23 |
| C# | `Low_Boundary` | 700 | 700 | 49 |
| C++ | `Low_Negative` | 1200 | 2000 | 18 |
| C# | `Low_Negative` | 450 | 850 | 18 |
| C++ | `Low_Single` | 1350 | 1750 | 23 |
| C# | `Low_Single` | 450 | 850 | 16 |
| C++ | `None_Boundary` | 1050 | 1450 | 8 |
| C# | `None_Boundary` | 450 | 850 | 23 |
| C++ | `None_Negative` | 1262.5 | 1362.5 | 64 |
| C# | `None_Negative` | 450 | 850 | 9 |
| C++ | `None_Single` | 1150 | 1550 | 24 |
| C# | `None_Single` | 450 | 850 | 6 |

##### Rozmiar danych: 10000 rekordów

| Język | Zestaw | Dolna granica [ns] | Górna granica [ns] | Liczba odstających |
|---|---|---:|---:|---:|
| C++ | `All_Boundary` | 14000 | 16400 | 10 |
| C# | `All_Boundary` | 3087.5 | 98987.5 | 19 |
| C++ | `All_Negative` | 14000 | 16400 | 14 |
| C# | `All_Negative` | 28450 | 61850 | 30 |
| C++ | `All_Single` | 13600 | 16800 | 16 |
| C# | `All_Single` | 21887.5 | 63787.5 | 27 |
| C++ | `Half_Boundary` | 19200 | 72000 | 2 |
| C# | `Half_Boundary` | 39050 | 53850 | 25 |
| C++ | `Half_Negative` | 29062.5 | 48362.5 | 8 |
| C# | `Half_Negative` | 37900 | 53100 | 18 |
| C++ | `Half_Single` | 31500 | 46900 | 6 |
| C# | `Half_Single` | 34662.5 | 58162.5 | 12 |
| C++ | `Low_Boundary` | 24037.5 | 54537.5 | 10 |
| C# | `Low_Boundary` | 10750 | 27150 | 14 |
| C++ | `Low_Negative` | 28987.5 | 59687.5 | 11 |
| C# | `Low_Negative` | 12050 | 25250 | 22 |
| C++ | `Low_Single` | 31137.5 | 52837.5 | 3 |
| C# | `Low_Single` | 12362.5 | 24462.5 | 22 |
| C++ | `None_Boundary` | 31850 | 46650 | 15 |
| C# | `None_Boundary` | 7762.5 | 22262.5 | 21 |
| C++ | `None_Negative` | 35037.5 | 46337.5 | 10 |
| C# | `None_Negative` | 9775 | 19175 | 34 |
| C++ | `None_Single` | 28412.5 | 48912.5 | 13 |
| C# | `None_Single` | 8012.5 | 20512.5 | 25 |

##### Rozmiar danych: 100000 rekordów

| Język | Zestaw | Dolna granica [ns] | Górna granica [ns] | Liczba odstających |
|---|---|---:|---:|---:|
| C++ | `All_Boundary` | 135887.5 | 187987.5 | 20 |
| C# | `All_Boundary` | -32887.5 | 1162412.5 | 11 |
| C++ | `All_Negative` | 155125 | 173925 | 39 |
| C# | `All_Negative` | 311000 | 959600 | 21 |
| C++ | `All_Single` | 134712.5 | 198412.5 | 11 |
| C# | `All_Single` | 278675 | 1198875 | 14 |
| C++ | `Half_Boundary` | 348012.5 | 598912.5 | 4 |
| C# | `Half_Boundary` | 508687.5 | 725187.5 | 24 |
| C++ | `Half_Negative` | 340450 | 632050 | 21 |
| C# | `Half_Negative` | 73962.5 | 1534262.5 | 2 |
| C++ | `Half_Single` | 408587.5 | 587287.5 | 28 |
| C# | `Half_Single` | 470037.5 | 1399137.5 | 5 |
| C++ | `Low_Boundary` | 381000 | 565400 | 12 |
| C# | `Low_Boundary` | 354512.5 | 440612.5 | 3 |
| C++ | `Low_Negative` | 378337.5 | 499437.5 | 14 |
| C# | `Low_Negative` | 373050 | 406450 | 22 |
| C++ | `Low_Single` | 332725 | 585725 | 11 |
| C# | `Low_Single` | 377950 | 398350 | 10 |
| C++ | `None_Boundary` | 423437.5 | 529737.5 | 34 |
| C# | `None_Boundary` | 355800 | 418200 | 5 |
| C++ | `None_Negative` | 443800 | 504800 | 25 |
| C# | `None_Negative` | 369375 | 391775 | 16 |
| C++ | `None_Single` | 442062.5 | 506762.5 | 30 |
| C# | `None_Single` | 313775 | 493175 | 2 |

### 4. Porównanie median czasu wykonania C++ i C#

Porównanie wykonano na podstawie median czasu wykonania obu implementacji. Różnicę procentową obliczono względem mediany C++ według wzoru:

Zmiana [%] = (mediana C# - mediana C++) / mediana C++ × 100%

Wartość dodatnia oznacza wyższy czas wykonania C#, natomiast wartość ujemna oznacza niższy czas wykonania C# w porównaniu z C++.

#### Rozmiar danych: 1000 rekordów

| Zestaw | Mediana C++ [ns] | Mediana C# [ns] | Zmiana [%] |
|---|---:|---:|---:|
| `All_Boundary` | 2900 | 3800 | +31.0% |
| `All_Negative` | 2900 | 5300 | +82.8% |
| `All_Single` | 2900 | 3800 | +31.0% |
| `Half_Boundary` | 2800 | 5150 | +83.9% |
| `Half_Negative` | 2900 | 4400 | +51.7% |
| `Half_Single` | 2800 | 2100 | -25.0% |
| `Low_Boundary` | 1600 | 700 | -56.2% |
| `Low_Negative` | 1600 | 700 | -56.2% |
| `Low_Single` | 1600 | 700 | -56.2% |
| `None_Boundary` | 1200 | 600 | -50.0% |
| `None_Negative` | 1300 | 600 | -53.8% |
| `None_Single` | 1300 | 600 | -53.8% |

#### Rozmiar danych: 10000 rekordów

| Zestaw | Mediana C++ [ns] | Mediana C# [ns] | Zmiana [%] |
|---|---:|---:|---:|
| `All_Boundary` | 15100 | 48400 | +220.5% |
| `All_Negative` | 15100 | 44200 | +192.7% |
| `All_Single` | 15100 | 39550 | +161.9% |
| `Half_Boundary` | 42150 | 45700 | +8.4% |
| `Half_Negative` | 38900 | 45500 | +17.0% |
| `Half_Single` | 39300 | 47350 | +20.5% |
| `Low_Boundary` | 40250 | 18500 | -54.0% |
| `Low_Negative` | 43300 | 17900 | -58.7% |
| `Low_Single` | 41300 | 17700 | -57.1% |
| `None_Boundary` | 38900 | 14000 | -64.0% |
| `None_Negative` | 40200 | 13900 | -65.4% |
| `None_Single` | 37700 | 13400 | -64.5% |

#### Rozmiar danych: 100000 rekordów

| Zestaw | Mediana C++ [ns] | Mediana C# [ns] | Zmiana [%] |
|---|---:|---:|---:|
| `All_Boundary` | 159950 | 507150 | +217.1% |
| `All_Negative` | 164150 | 608950 | +271.0% |
| `All_Single` | 167950 | 743950 | +343.0% |
| `Half_Boundary` | 466350 | 610400 | +30.9% |
| `Half_Negative` | 464500 | 921950 | +98.5% |
| `Half_Single` | 494600 | 947000 | +91.5% |
| `Low_Boundary` | 483150 | 392800 | -18.7% |
| `Low_Negative` | 432000 | 389050 | -9.9% |
| `Low_Single` | 447800 | 387950 | -13.4% |
| `None_Boundary` | 471250 | 383250 | -18.7% |
| `None_Negative` | 473100 | 379200 | -19.8% |
| `None_Single` | 473150 | 406750 | -14.0% |

#### 4.1. Wniosek

Implementacja C# była szybsza w **19 z 36 przypadków** (52.78%). Implementacja C++ uzyskała niższą medianę w 17 przypadkach, a w 0 przypadkach mediany były równe.

### 5. Wykresy porównujące mediany czasu wykonania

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

