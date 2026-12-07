# Raport z analizy wydajności benchmarku

**Data analizy:** `2026-12-07 20:21:35`

### 1. Podstawowe statystyki czasowe

Min, max, zakres, średnia arytmetyczna i mediana.

#### Rozmiar danych: 1000 rekordów

| Język | Zestaw | Min [ns] | Max [ns] | Zakres [ns] | Średnia [ns] | Mediana [ns] |
|---|---|---:|---:|---:|---:|---:|
| C++ | `All_Boundary` | 2000 | 3900 | 1900 | 2228.5 | 2100 |
| C# | `All_Boundary` | 2100 | 29800 | 27700 | 4529 | 5100 |
| C++ | `All_Negative` | 2000 | 4200 | 2200 | 2111 | 2100 |
| C# | `All_Negative` | 1800 | 595100 | 593300 | 7367.5 | 5000 |
| C++ | `All_Single` | 2000 | 5400 | 3400 | 2270.5 | 2100 |
| C# | `All_Single` | 1600 | 3200 | 1600 | 2096 | 2000 |
| C++ | `Half_Boundary` | 1800 | 8300 | 6500 | 2321 | 2000 |
| C# | `Half_Boundary` | 2600 | 54900 | 52300 | 4829.5 | 4000 |
| C++ | `Half_Negative` | 1800 | 6800 | 5000 | 1976 | 1900 |
| C# | `Half_Negative` | 2000 | 13400 | 11400 | 4718.5 | 4300 |
| C++ | `Half_Single` | 1800 | 6100 | 4300 | 2010.5 | 1900 |
| C# | `Half_Single` | 2100 | 10400 | 8300 | 3352.5 | 3200 |
| C++ | `Low_Boundary` | 800 | 4600 | 3800 | 1006 | 900 |
| C# | `Low_Boundary` | 600 | 249900 | 249300 | 2222 | 900 |
| C++ | `Low_Negative` | 800 | 3400 | 2600 | 959.5 | 900 |
| C# | `Low_Negative` | 700 | 6600 | 5900 | 992.5 | 800 |
| C++ | `Low_Single` | 800 | 3200 | 2400 | 984 | 900 |
| C# | `Low_Single` | 700 | 6700 | 6000 | 982.5 | 800 |
| C++ | `None_Boundary` | 600 | 3300 | 2700 | 747 | 700 |
| C# | `None_Boundary` | 700 | 14600 | 13900 | 1577.5 | 1000 |
| C++ | `None_Negative` | 600 | 2900 | 2300 | 746 | 700 |
| C# | `None_Negative` | 700 | 3300 | 2600 | 939 | 900 |
| C++ | `None_Single` | 600 | 3000 | 2400 | 667 | 600 |
| C# | `None_Single` | 700 | 2800 | 2100 | 810 | 800 |

#### Rozmiar danych: 10000 rekordów

| Język | Zestaw | Min [ns] | Max [ns] | Zakres [ns] | Średnia [ns] | Mediana [ns] |
|---|---|---:|---:|---:|---:|---:|
| C++ | `All_Boundary` | 11400 | 37500 | 26100 | 14524 | 11900 |
| C# | `All_Boundary` | 14100 | 200900 | 186800 | 26162.5 | 18700 |
| C++ | `All_Negative` | 10400 | 90100 | 79700 | 13652.5 | 10900 |
| C# | `All_Negative` | 14300 | 527300 | 513000 | 24341 | 15650 |
| C++ | `All_Single` | 10400 | 56900 | 46500 | 11723 | 10800 |
| C# | `All_Single` | 14200 | 84600 | 70400 | 20381 | 16100 |
| C++ | `Half_Boundary` | 9900 | 55600 | 45700 | 13169.5 | 13000 |
| C# | `Half_Boundary` | 13000 | 111200 | 98200 | 17884 | 17300 |
| C++ | `Half_Negative` | 9700 | 39900 | 30200 | 11098 | 10000 |
| C# | `Half_Negative` | 12800 | 208200 | 195400 | 23139 | 18850 |
| C++ | `Half_Single` | 9800 | 47400 | 37600 | 12647.5 | 10400 |
| C# | `Half_Single` | 12500 | 193400 | 180900 | 16110 | 13600 |
| C++ | `Low_Boundary` | 6400 | 47700 | 41300 | 8398.5 | 7300 |
| C# | `Low_Boundary` | 6500 | 24400 | 17900 | 7016.5 | 6700 |
| C++ | `Low_Negative` | 7100 | 29600 | 22500 | 7553 | 7200 |
| C# | `Low_Negative` | 6500 | 31600 | 25100 | 7231.5 | 6700 |
| C++ | `Low_Single` | 7000 | 33400 | 26400 | 8269.5 | 7200 |
| C# | `Low_Single` | 6500 | 27100 | 20600 | 7354.5 | 6600 |
| C++ | `None_Boundary` | 6400 | 28500 | 22100 | 6907.5 | 6600 |
| C# | `None_Boundary` | 6400 | 22700 | 16300 | 6727 | 6500 |
| C++ | `None_Negative` | 6500 | 27500 | 21000 | 6760.5 | 6500 |
| C# | `None_Negative` | 6400 | 23800 | 17400 | 6677.5 | 6500 |
| C++ | `None_Single` | 5600 | 35000 | 29400 | 7422.5 | 6500 |
| C# | `None_Single` | 6400 | 34100 | 27700 | 6873.5 | 6500 |

#### Rozmiar danych: 100000 rekordów

| Język | Zestaw | Min [ns] | Max [ns] | Zakres [ns] | Średnia [ns] | Mediana [ns] |
|---|---|---:|---:|---:|---:|---:|
| C++ | `All_Boundary` | 103500 | 330700 | 227200 | 121473.5 | 110550 |
| C# | `All_Boundary` | 144900 | 2363000 | 2218100 | 274227 | 218100 |
| C++ | `All_Negative` | 106100 | 267300 | 161200 | 116122 | 110300 |
| C# | `All_Negative` | 144500 | 1311000 | 1166500 | 220075 | 201300 |
| C++ | `All_Single` | 106800 | 172500 | 65700 | 116695.5 | 112150 |
| C# | `All_Single` | 144700 | 507700 | 363000 | 224617.5 | 195600 |
| C++ | `Half_Boundary` | 323300 | 544300 | 221000 | 349748 | 334150 |
| C# | `Half_Boundary` | 307900 | 845500 | 537600 | 370773 | 339650 |
| C++ | `Half_Negative` | 317600 | 699900 | 382300 | 341473 | 327400 |
| C# | `Half_Negative` | 307100 | 1838800 | 1531700 | 401378.5 | 395150 |
| C++ | `Half_Single` | 314300 | 734900 | 420600 | 354151 | 332850 |
| C# | `Half_Single` | 302200 | 774900 | 472700 | 343007.5 | 319700 |
| C++ | `Low_Boundary` | 267000 | 397700 | 130700 | 287980 | 277250 |
| C# | `Low_Boundary` | 229800 | 670700 | 440900 | 259590.5 | 240400 |
| C++ | `Low_Negative` | 265400 | 640100 | 374700 | 288252 | 275800 |
| C# | `Low_Negative` | 228500 | 496600 | 268100 | 245814.5 | 238000 |
| C++ | `Low_Single` | 263200 | 433000 | 169800 | 276007.5 | 270900 |
| C# | `Low_Single` | 223000 | 631500 | 408500 | 238469 | 228550 |
| C++ | `None_Boundary` | 262900 | 335400 | 72500 | 276882 | 269200 |
| C# | `None_Boundary` | 222900 | 670400 | 447500 | 253601 | 237000 |
| C++ | `None_Negative` | 261100 | 1008700 | 747600 | 292055.5 | 273000 |
| C# | `None_Negative` | 224400 | 413200 | 188800 | 249705.5 | 242850 |
| C++ | `None_Single` | 265800 | 1171500 | 905700 | 310519 | 299900 |
| C# | `None_Single` | 224500 | 359600 | 135100 | 241591 | 234200 |

### 2. Analiza kwartylowa i rozstęp międzykwartylowy (IQR)

Kwartyle Q1, Q2 i Q3 oraz rozstęp międzykwartylowy obliczono na podstawie uporządkowanych pomiarów, stosując interpolację liniową.

#### Rozmiar danych: 1000 rekordów

| Język | Zestaw | Q1 (25%) [ns] | Q2 (50%) [ns] | Q3 (75%) [ns] | IQR [ns] |
|---|---|---:|---:|---:|---:|
| C++ | `All_Boundary` | 2000 | 2100 | 2200 | 200 |
| C# | `All_Boundary` | 2675 | 5100 | 5500 | 2825 |
| C++ | `All_Negative` | 2000 | 2100 | 2100 | 100 |
| C# | `All_Negative` | 2600 | 5000 | 5500 | 2900 |
| C++ | `All_Single` | 2100 | 2100 | 2100 | 0 |
| C# | `All_Single` | 1900 | 2000 | 2200 | 300 |
| C++ | `Half_Boundary` | 1900 | 2000 | 2500 | 600 |
| C# | `Half_Boundary` | 3500 | 4000 | 5500 | 2000 |
| C++ | `Half_Negative` | 1900 | 1900 | 2000 | 100 |
| C# | `Half_Negative` | 3400 | 4300 | 5600 | 2200 |
| C++ | `Half_Single` | 1900 | 1900 | 2000 | 100 |
| C# | `Half_Single` | 3000 | 3200 | 3600 | 600 |
| C++ | `Low_Boundary` | 800 | 900 | 1100 | 300 |
| C# | `Low_Boundary` | 800 | 900 | 900 | 100 |
| C++ | `Low_Negative` | 800 | 900 | 1100 | 300 |
| C# | `Low_Negative` | 700 | 800 | 1000 | 300 |
| C++ | `Low_Single` | 800 | 900 | 1100 | 300 |
| C# | `Low_Single` | 700 | 800 | 1000 | 300 |
| C++ | `None_Boundary` | 700 | 700 | 800 | 100 |
| C# | `None_Boundary` | 800 | 1000 | 1000 | 200 |
| C++ | `None_Negative` | 600 | 700 | 800 | 200 |
| C# | `None_Negative` | 900 | 900 | 1000 | 100 |
| C++ | `None_Single` | 600 | 600 | 700 | 100 |
| C# | `None_Single` | 800 | 800 | 800 | 0 |

#### Rozmiar danych: 10000 rekordów

| Język | Zestaw | Q1 (25%) [ns] | Q2 (50%) [ns] | Q3 (75%) [ns] | IQR [ns] |
|---|---|---:|---:|---:|---:|
| C++ | `All_Boundary` | 11600 | 11900 | 18625 | 7025 |
| C# | `All_Boundary` | 16800 | 18700 | 23525 | 6725 |
| C++ | `All_Negative` | 10600 | 10900 | 16625 | 6025 |
| C# | `All_Negative` | 15100 | 15650 | 17300 | 2200 |
| C++ | `All_Single` | 10700 | 10800 | 11325 | 625 |
| C# | `All_Single` | 15100 | 16100 | 18825 | 3725 |
| C++ | `Half_Boundary` | 10100 | 13000 | 14500 | 4400 |
| C# | `Half_Boundary` | 14300 | 17300 | 18600 | 4300 |
| C++ | `Half_Negative` | 9900 | 10000 | 10225 | 325 |
| C# | `Half_Negative` | 14275 | 18850 | 21025 | 6750 |
| C++ | `Half_Single` | 10100 | 10400 | 14400 | 4300 |
| C# | `Half_Single` | 13200 | 13600 | 14225 | 1025 |
| C++ | `Low_Boundary` | 7200 | 7300 | 7700 | 500 |
| C# | `Low_Boundary` | 6600 | 6700 | 7100 | 500 |
| C++ | `Low_Negative` | 7200 | 7200 | 7300 | 100 |
| C# | `Low_Negative` | 6600 | 6700 | 7100 | 500 |
| C++ | `Low_Single` | 7100 | 7200 | 7925 | 825 |
| C# | `Low_Single` | 6600 | 6600 | 7100 | 500 |
| C++ | `None_Boundary` | 6500 | 6600 | 6600 | 100 |
| C# | `None_Boundary` | 6400 | 6500 | 6500 | 100 |
| C++ | `None_Negative` | 6500 | 6500 | 6600 | 100 |
| C# | `None_Negative` | 6500 | 6500 | 6500 | 0 |
| C++ | `None_Single` | 6400 | 6500 | 7700 | 1300 |
| C# | `None_Single` | 6400 | 6500 | 6500 | 100 |

#### Rozmiar danych: 100000 rekordów

| Język | Zestaw | Q1 (25%) [ns] | Q2 (50%) [ns] | Q3 (75%) [ns] | IQR [ns] |
|---|---|---:|---:|---:|---:|
| C++ | `All_Boundary` | 106900 | 110550 | 122925 | 16025 |
| C# | `All_Boundary` | 177700 | 218100 | 342150 | 164450 |
| C++ | `All_Negative` | 108800 | 110300 | 112950 | 4150 |
| C# | `All_Negative` | 183375 | 201300 | 223025 | 39650 |
| C++ | `All_Single` | 108975 | 112150 | 116300 | 7325 |
| C# | `All_Single` | 178300 | 195600 | 231850 | 53550 |
| C++ | `Half_Boundary` | 328600 | 334150 | 358000 | 29400 |
| C# | `Half_Boundary` | 323550 | 339650 | 398350 | 74800 |
| C++ | `Half_Negative` | 322500 | 327400 | 339050 | 16550 |
| C# | `Half_Negative` | 322300 | 395150 | 406700 | 84400 |
| C++ | `Half_Single` | 326500 | 332850 | 389725 | 63225 |
| C# | `Half_Single` | 314400 | 319700 | 336975 | 22575 |
| C++ | `Low_Boundary` | 272500 | 277250 | 300950 | 28450 |
| C# | `Low_Boundary` | 236800 | 240400 | 269550 | 32750 |
| C++ | `Low_Negative` | 270500 | 275800 | 293200 | 22700 |
| C# | `Low_Negative` | 236300 | 238000 | 241550 | 5250 |
| C++ | `Low_Single` | 268475 | 270900 | 275550 | 7075 |
| C# | `Low_Single` | 225575 | 228550 | 235250 | 9675 |
| C++ | `None_Boundary` | 266100 | 269200 | 282600 | 16500 |
| C# | `None_Boundary` | 231200 | 237000 | 256250 | 25050 |
| C++ | `None_Negative` | 267200 | 273000 | 293125 | 25925 |
| C# | `None_Negative` | 235275 | 242850 | 260875 | 25600 |
| C++ | `None_Single` | 281925 | 299900 | 314075 | 32150 |
| C# | `None_Single` | 231675 | 234200 | 244925 | 13250 |

### 3. Analiza wartości odstających

Potencjalne wartości odstające wyznaczono za pomocą reguły Tukeya. Za wartości odstające uznano pomiary mniejsze od dolnej granicy lub większe od górnej granicy, obliczonych według wzorów:

- Dolna granica = Q1 - 1,5 × IQR
- Górna granica = Q3 + 1,5 × IQR

#### 3.1. Podsumowanie

##### Rozmiar danych: 1000 rekordów

| Język | Zestaw | Dolna granica [ns] | Górna granica [ns] | Liczba odstających |
|---|---|---:|---:|---:|
| C++ | `All_Boundary` | 1700 | 2500 | 17 |
| C# | `All_Boundary` | -1562.5 | 9737.5 | 1 |
| C++ | `All_Negative` | 1850 | 2250 | 11 |
| C# | `All_Negative` | -1750 | 9850 | 3 |
| C++ | `All_Single` | 2100 | 2100 | 86 |
| C# | `All_Single` | 1450 | 2650 | 12 |
| C++ | `Half_Boundary` | 1000 | 3400 | 4 |
| C# | `Half_Boundary` | 500 | 8500 | 4 |
| C++ | `Half_Negative` | 1750 | 2150 | 13 |
| C# | `Half_Negative` | 100 | 8900 | 4 |
| C++ | `Half_Single` | 1750 | 2150 | 14 |
| C# | `Half_Single` | 2100 | 4500 | 15 |
| C++ | `Low_Boundary` | 350 | 1550 | 4 |
| C# | `Low_Boundary` | 650 | 1050 | 16 |
| C++ | `Low_Negative` | 350 | 1550 | 3 |
| C# | `Low_Negative` | 250 | 1450 | 9 |
| C++ | `Low_Single` | 350 | 1550 | 6 |
| C# | `Low_Single` | 250 | 1450 | 8 |
| C++ | `None_Boundary` | 550 | 950 | 12 |
| C# | `None_Boundary` | 500 | 1300 | 18 |
| C++ | `None_Negative` | 300 | 1100 | 3 |
| C# | `None_Negative` | 750 | 1150 | 6 |
| C++ | `None_Single` | 450 | 850 | 7 |
| C# | `None_Single` | 800 | 800 | 9 |

##### Rozmiar danych: 10000 rekordów

| Język | Zestaw | Dolna granica [ns] | Górna granica [ns] | Liczba odstających |
|---|---|---:|---:|---:|
| C++ | `All_Boundary` | 1062.5 | 29162.5 | 1 |
| C# | `All_Boundary` | 6712.5 | 33612.5 | 26 |
| C++ | `All_Negative` | 1562.5 | 25662.5 | 3 |
| C# | `All_Negative` | 11800 | 20600 | 42 |
| C++ | `All_Single` | 9762.5 | 12262.5 | 23 |
| C# | `All_Single` | 9512.5 | 24412.5 | 21 |
| C++ | `Half_Boundary` | 3500 | 21100 | 6 |
| C# | `Half_Boundary` | 7850 | 25050 | 10 |
| C++ | `Half_Negative` | 9412.5 | 10712.5 | 40 |
| C# | `Half_Negative` | 4150 | 31150 | 21 |
| C++ | `Half_Single` | 3650 | 20850 | 4 |
| C# | `Half_Single` | 11662.5 | 15762.5 | 28 |
| C++ | `Low_Boundary` | 6450 | 8450 | 28 |
| C# | `Low_Boundary` | 5850 | 7850 | 9 |
| C++ | `Low_Negative` | 7050 | 7450 | 25 |
| C# | `Low_Negative` | 5850 | 7850 | 10 |
| C++ | `Low_Single` | 5862.5 | 9162.5 | 31 |
| C# | `Low_Single` | 5850 | 7850 | 28 |
| C++ | `None_Boundary` | 6350 | 6750 | 35 |
| C# | `None_Boundary` | 6250 | 6650 | 8 |
| C++ | `None_Negative` | 6350 | 6750 | 10 |
| C# | `None_Negative` | 6500 | 6500 | 33 |
| C++ | `None_Single` | 4450 | 9650 | 11 |
| C# | `None_Single` | 6250 | 6650 | 10 |

##### Rozmiar danych: 100000 rekordów

| Język | Zestaw | Dolna granica [ns] | Górna granica [ns] | Liczba odstających |
|---|---|---:|---:|---:|
| C++ | `All_Boundary` | 82862.5 | 146962.5 | 26 |
| C# | `All_Boundary` | -68975 | 588825 | 6 |
| C++ | `All_Negative` | 102575 | 119175 | 24 |
| C# | `All_Negative` | 123900 | 282500 | 17 |
| C++ | `All_Single` | 97987.5 | 127287.5 | 31 |
| C# | `All_Single` | 97975 | 312175 | 30 |
| C++ | `Half_Boundary` | 284500 | 402100 | 20 |
| C# | `Half_Boundary` | 211350 | 510550 | 7 |
| C++ | `Half_Negative` | 297675 | 363875 | 27 |
| C# | `Half_Negative` | 195700 | 533300 | 8 |
| C++ | `Half_Single` | 231662.5 | 484562.5 | 1 |
| C# | `Half_Single` | 280537.5 | 370837.5 | 38 |
| C++ | `Low_Boundary` | 229825 | 343625 | 4 |
| C# | `Low_Boundary` | 187675 | 318675 | 9 |
| C++ | `Low_Negative` | 236450 | 327250 | 16 |
| C# | `Low_Negative` | 228425 | 249425 | 28 |
| C++ | `Low_Single` | 257862.5 | 286162.5 | 26 |
| C# | `Low_Single` | 211062.5 | 249762.5 | 29 |
| C++ | `None_Boundary` | 241350 | 307350 | 15 |
| C# | `None_Boundary` | 193625 | 293825 | 12 |
| C++ | `None_Negative` | 228312.5 | 332012.5 | 12 |
| C# | `None_Negative` | 196875 | 299275 | 6 |
| C++ | `None_Single` | 233700 | 362300 | 16 |
| C# | `None_Single` | 211800 | 264800 | 17 |

### 4. Porównanie median czasu wykonania C++ i C#

Porównanie wykonano na podstawie median czasu wykonania obu implementacji. Różnicę procentową obliczono względem mediany C++ według wzoru:

Zmiana [%] = (mediana C# - mediana C++) / mediana C++ × 100%

Wartość dodatnia oznacza wyższy czas wykonania C#, natomiast wartość ujemna oznacza niższy czas wykonania C# w porównaniu z C++.

#### Rozmiar danych: 1000 rekordów

| Zestaw | Mediana C++ [ns] | Mediana C# [ns] | Zmiana [%] |
|---|---:|---:|---:|
| `All_Boundary` | 2100 | 5100 | +142.9% |
| `All_Negative` | 2100 | 5000 | +138.1% |
| `All_Single` | 2100 | 2000 | -4.8% |
| `Half_Boundary` | 2000 | 4000 | +100.0% |
| `Half_Negative` | 1900 | 4300 | +126.3% |
| `Half_Single` | 1900 | 3200 | +68.4% |
| `Low_Boundary` | 900 | 900 | +0.0% |
| `Low_Negative` | 900 | 800 | -11.1% |
| `Low_Single` | 900 | 800 | -11.1% |
| `None_Boundary` | 700 | 1000 | +42.9% |
| `None_Negative` | 700 | 900 | +28.6% |
| `None_Single` | 600 | 800 | +33.3% |

#### Rozmiar danych: 10000 rekordów

| Zestaw | Mediana C++ [ns] | Mediana C# [ns] | Zmiana [%] |
|---|---:|---:|---:|
| `All_Boundary` | 11900 | 18700 | +57.1% |
| `All_Negative` | 10900 | 15650 | +43.6% |
| `All_Single` | 10800 | 16100 | +49.1% |
| `Half_Boundary` | 13000 | 17300 | +33.1% |
| `Half_Negative` | 10000 | 18850 | +88.5% |
| `Half_Single` | 10400 | 13600 | +30.8% |
| `Low_Boundary` | 7300 | 6700 | -8.2% |
| `Low_Negative` | 7200 | 6700 | -6.9% |
| `Low_Single` | 7200 | 6600 | -8.3% |
| `None_Boundary` | 6600 | 6500 | -1.5% |
| `None_Negative` | 6500 | 6500 | +0.0% |
| `None_Single` | 6500 | 6500 | +0.0% |

#### Rozmiar danych: 100000 rekordów

| Zestaw | Mediana C++ [ns] | Mediana C# [ns] | Zmiana [%] |
|---|---:|---:|---:|
| `All_Boundary` | 110550 | 218100 | +97.3% |
| `All_Negative` | 110300 | 201300 | +82.5% |
| `All_Single` | 112150 | 195600 | +74.4% |
| `Half_Boundary` | 334150 | 339650 | +1.6% |
| `Half_Negative` | 327400 | 395150 | +20.7% |
| `Half_Single` | 332850 | 319700 | -4.0% |
| `Low_Boundary` | 277250 | 240400 | -13.3% |
| `Low_Negative` | 275800 | 238000 | -13.7% |
| `Low_Single` | 270900 | 228550 | -15.6% |
| `None_Boundary` | 269200 | 237000 | -12.0% |
| `None_Negative` | 273000 | 242850 | -11.0% |
| `None_Single` | 299900 | 234200 | -21.9% |

#### 4.1. Wniosek

Implementacja C++ była szybsza w **19 z 36 przypadków** (52.78%). Implementacja C# uzyskała niższą medianę w 14 przypadkach, a w 3 przypadkach mediany były równe.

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

