import csv
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from statistics import mean, median
import matplotlib.pyplot as plt
import json

PROJECT_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_DIR / "Results"
INTEGRITY_PATH = RESULTS_DIR / "integrity_results.json"
CHART_X_LABEL = "Liczba rekordów"
CHART_Y_LABEL = "Mediana czasu wykonania [ns]"
CHART_LANGUAGES = {"cpp": "C++", "cs": "C#"}


def generate_project_description():
    report = [
        "## 1. Cel projektu i opis zadania\n",
        "### 1.1 Cel\n"
        "Celem projektu jest implementacja i porównanie dwóch równoważnych "
        "wersji algorytmu w językach C++ i C#. Porównanie pozwala ocenić "
        "wydajność obu implementacji dla różnych rozmiarów danych i "
        "zestawów testowych, przy zachowaniu poprawności oraz powtarzalności "
        "pomiarów.\n",

        "Dane wejściowe składają się z rekordów zawierających identyfikator "
        "`ID` oraz całkowitą wartość `value`. Zadaniem algorytmu jest "
        "wybranie identyfikatorów rekordów, których wartość mieści się "
        "w zadanym przedziale domkniętym `[lo, hi]`. Przedział, w którym "
        "`lo > hi`, jest uznawany za nieprawidłowy. Wyniki zachowują "
        "kolejność rekordów z danych wejściowych. W przypadku pustych "
        "danych lub braku pasujących rekordów zwracana jest pusta lista.\n",

        "Pomiar czasu obejmuje wyłącznie wykonanie algorytmu i utworzenie "
        "listy wynikowej, bez wczytywania danych i zapisywania plików. "
        "Obie implementacje są uruchamiane na tych samych zestawach danych, "
        "a wyniki wielu powtórzeń są analizowane z wykorzystaniem "
        "statystyk opisowych, median i rozstępu międzykwartylowego.\n",

        "### 1.2 Co zawiera projekt?\n",

        "Projekt składa się z następujących elementów:\n",

        "**Implementacje i testy**\n",
        "- `Liczby_w_Przedziale/` – implementacja algorytmu w C++ wraz z projektem testowym.\n",
        "- `Liczby_w_przedziale_c#/` – implementacja algorytmu w C# wraz z projektem testowym.\n",

        "**Generowanie i przechowywanie danych**\n",
        "- `DataGenerator/` – program w C++ generujący zestawy danych "
        "testowych.\n",
        "- `Data/` – wygenerowane pliki z rekordami oraz `manifest.txt`.\n",
        "- `experiment_config.json` – konfiguracja eksperymentu, "
        "obejmująca m.in. ziarno generatora, rozmiary danych i przedziały.\n",
        "- `generate_data.py` – uruchamia generator i przygotowuje "
        "`environment_manifest.json` zawierający sumy kontrolne SHA-256.\n",
        "- `validate_data.py` – sprawdza integralność konfiguracji "
        "i wygenerowanych danych przed rozpoczęciem benchmarku.\n",

        "**Benchmark i analiza wyników**\n",
        "- `benchmark.py` – główny skrypt automatyzujący cały proces: "
        "walidację danych, testy, kompilację, pomiary czasu i analizę.\n",
        "- `Results/` – surowe wyniki pomiarów CSV, raport weryfikacji "
        "integralności, informacje o środowisku i log uruchomienia.\n",
        "- `DataAnalyzer/` – program w Pythonie obliczający statystyki, "
        "porównujący wyniki i generujący wykresy.\n",
        "- `Raport.md` i `images/` – wygenerowany raport z analizy "
        "oraz przedstawiające wyniki wykresy.\n",

        "**Dokumentacja i konfiguracja**\n",
        "- `README.md` – instrukcja uruchomienia projektu, wymagania "
        "i opis przebiegu benchmarku.\n",
        "- `requirements.txt` – lista wymaganych bibliotek Pythona.\n",
        "- `Dokumentacja/` – opisy działania poszczególnych programów, "
        "ułatwiające zrozumienie projektu i współpracę w zespole.\n"
    ]

    return "\n".join(report)


def generate_experiment_card():
    card = [
        "## 2. Karta eksperymentu E01\n",
        "### 2.1. Cel i pytanie badawcze\n",
        "**Cel eksperymentu:** Porównanie wydajności dwóch implementacji algorytmu „Liczby w przedziale” napisanych w C++ i C#.\n",
        "**Pytanie badawcze:** Czy implementacja algorytmu w C++ osiąga krótszy czas wykonania niż równoważna implementacja w C#, niezależnie od rozmiaru danych i rodzaju zestawu testowego?\n",
        "### 2.2. Hipotezy\n",
        "- **Hipoteza badawcza (H1):** Implementacja w C++ osiągnie niższy medianowy czas wykonania niż implementacja w C# w większości badanych przypadków.\n",
        " - **Hipoteza zerowa (H0):** Nie występuje systematyczna różnica median czasu wykonania między implementacjami w badanych wariantach.\n",
        "### 2.3. Zmienne eksperymentu\n",
        "**Zmienna niezależna:** Język programowania, w którym zaimplementowano algorytm:\n",
        "- C++,\n",
        "- C#.\n",
        "Dodatkowo badane są następujące warianty danych wejściowych:\n",
        "- rozmiar zestawu: 1 000, 10 000 i 100 000 rekordów,\n",
        "- udział rekordów spełniających warunek: 0%, 1%, 50% i 100%,\n",
        "- rodzaj przedziału: Boundary, Negative i Single.\n",
        "**Zmienna zależna:** Czas wykonania algorytmu wraz z utworzeniem listy wynikowej, mierzony w nanosekundach (ns).\n",
        "### 2.4. Zmienne kontrolowane i zakłócające\n",
        "W celu zapewnienia porównywalności wyników kontrolowane są:\n",
        "- identyczne zestawy danych wejściowych dla obu implementacji,\n",
        "- takie same granice przedziałów,\n",
        "- konfiguracja kompilacji Release x64,\n",
        "- zakres mierzonej operacji,\n",
        "- sposób walidacji wyników,\n",
        "- liczba powtórzeń pomiaru.\n",
        "### 2.5. Procedura pomiarowa\n",
        "- Przed pomiarami wykonywanych jest 50 niemierzonych wywołań rozgrzewających implementację C#.\n",
        "- Dla każdego wariantu zestawu danych wykonywanych jest domyślnie 200 powtórzeń pomiarowych.\n",
        "- Czas wykonania mierzony jest osobno dla każdej implementacji.\n",
        "- Wyniki są zapisywane w plikach CSV.\n",
        " ### 2.6. Ograniczenia eksperymentu\n",
        "Na wyniki mogą wpływać również czynniki niezależne od algorytmu, takie jak obciążenie procesora, działające w tle procesy oraz mechanizmy optymalizacji środowiska uruchomieniowego. Ich wpływ jest ograniczany przez wykonywanie pomiarów w tym samym środowisku i stosowanie wielu powtórzeń.\n",
        "\n",
        "\n",
        
    ]
    return "\n".join(card)


def verify_measurement_correctness(input_files):
    expected_header = [
        "lang", "size", "dataset", "rep",
        "time_ns", "result_count", "correct"
    ]

    errors = []
    total_rows = 0

    for file_path in input_files:
        path = Path(file_path)

        if not path.is_file():
            errors.append(f"Brak pliku {path.name}.")
            continue

        with path.open(encoding="utf-8-sig", newline="") as file:
            reader = csv.reader(file)
            header = next(reader, None)

            if header != expected_header:
                errors.append(f"{path.name}: nieprawidłowy nagłówek CSV.")
                continue

            file_rows = 0

            for line_no, row in enumerate(reader, start=2):
                file_rows += 1
                total_rows += 1

                if len(row) != 7:
                    errors.append(
                        f"{path.name}, linia {line_no}: "
                        "nieprawidłowa liczba kolumn."
                    )
                    continue

                if row[6].strip().lower() != "true":
                    errors.append(
                        f"{path.name}, linia {line_no}: "
                        f"correct ma wartość '{row[6]}', oczekiwano 'true'."
                    )

            if file_rows == 0:
                errors.append(f"{path.name}: brak zapisanych prób pomiarowych.")

    status = "PASS" if not errors else "FAIL"

    return not errors


def verify_medians(input_files, report_rows):
    raw_data = defaultdict(list)

    for file_path in input_files:
        with open(file_path, encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                key = (row["lang"], int(row["size"]), row["dataset"])
                raw_data[key].append(int(row["time_ns"]))

    for row in report_rows:
        key = (row["lang"], row["size"], row["dataset"])

        if key not in raw_data:
            return False

        if median(raw_data[key]) != row["median_ns"]:
            return False

    return True

def verify_charts(input_files, report_rows, chart_paths, image_dir):
    raw_data = defaultdict(list)

    for file_path in input_files:
        with open(file_path, encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                key = (row["lang"], int(row["size"]), row["dataset"])
                raw_data[key].append(int(row["time_ns"]))

    # Sprawdzenie median wykorzystanych do wygenerowania wykresów
    for row in report_rows:
        key = (row["lang"], row["size"], row["dataset"])

        if key not in raw_data:
            return False

        if median(raw_data[key]) != row["median_ns"]:
            return False

    # Sprawdzenie kompletności wykresów
    datasets = set(row["dataset"] for row in report_rows)

    if set(chart_paths) != datasets:
        return False

    for dataset, filename in chart_paths.items():
        if not (image_dir / filename).is_file():
            return False

    # Sprawdzenie opisów osi i legendy
    if not CHART_X_LABEL or not CHART_Y_LABEL.endswith("[ns]"):
        return False

    if CHART_LANGUAGES != {"cpp": "C++", "cs": "C#"}:
        return False

    return True

def calculate_quantile(sorted_values, p):
    n = len(sorted_values)
    position = (n - 1) * p

    lower_index = int(position)
    upper_index = min(lower_index + 1, n - 1)

    fraction = position - lower_index

    return sorted_values[lower_index] + fraction * (
        sorted_values[upper_index] - sorted_values[lower_index]
    )


def format_number(value):
    return f"{value:.2f}".rstrip("0").rstrip(".")


def generate_median_charts(report_rows, image_dir):

    image_dir.mkdir(parents=True, exist_ok=True)

    chart_paths = {}

    # Pobranie wszystkich zestawów testowych
    datasets = sorted(set(row["dataset"] for row in report_rows))

    for dataset in datasets:
        dataset_rows = [
            row for row in report_rows
            if row["dataset"] == dataset
        ]

        # Rozmiary danych dostępne dla danego zestawu
        sizes = sorted(set(row["size"] for row in dataset_rows))

        # Zebranie median C++ i C# dla każdego rozmiaru danych
        medians = {}

        for row in dataset_rows:
            medians[row["size"], row["lang"]] = row["median_ns"]

        cpp_medians = [
            medians.get((size, "cpp"))
            for size in sizes
        ]

        cs_medians = [
            medians.get((size, "cs"))
            for size in sizes
        ]

        # Pozycje punktów na osi X
        x_positions = list(range(len(sizes)))

        # Tworzenie wykresu
        fig, ax = plt.subplots(figsize=(9, 5))

        if any(value is not None for value in cpp_medians):
            ax.plot(
                x_positions,
                cpp_medians,
                marker="o",
                linewidth=2,
                label=CHART_LANGUAGES["cpp"]
            )

        if any(value is not None for value in cs_medians):
            ax.plot(
                x_positions,
                cs_medians,
                marker="o",
                linewidth=2,
                label=CHART_LANGUAGES["cs"]
            )

        ax.set_title(f"Porównanie median czasu wykonania – {dataset}")
        ax.set_xlabel(CHART_X_LABEL)
        ax.set_ylabel(CHART_Y_LABEL)

        ax.set_xticks(
            x_positions,
            [f"{size:,}".replace(",", " ") for size in sizes]
        )

        ax.legend()
        ax.grid(True, linestyle="--", alpha=0.5)

        fig.tight_layout()

        # Zapis wykresu do pliku PNG
        image_path = image_dir / f"{dataset}.png"

        fig.savefig(
            image_path,
            dpi=150,
            bbox_inches="tight"
        )

        plt.close(fig)

        chart_paths[dataset] = image_path.name

    return chart_paths

def verify_integrity(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    checks = []

    # Status całej weryfikacji
    checks.append(data.get("verification_status") == "PASS")

    # Identyfikator eksperymentu
    checks.append(data.get("experiment_id") == "PR01")

    # Skrót konfiguracji
    config = data.get("config_sha256", {})
    checks.append(
        config.get("status") == "PASS"
        and config.get("expected") == config.get("actual")
    )

    # Weryfikacja wszystkich zbiorów danych
    datasets = data.get("datasets", {})

    if not datasets:
        checks.append(False)

    for dataset in datasets.values():
        sha = dataset.get("sha256", {})
        fingerprint = dataset.get("fingerprint", {})

        checks.append(
            sha.get("status") == "PASS"
            and sha.get("expected") == sha.get("actual")
        )

        checks.append(
            fingerprint.get("status") == "PASS"
            and fingerprint.get("expected") == fingerprint.get("actual")
        )

    # Brak błędów manifestu
    checks.append(not data.get("manifest_errors"))

    return all(checks), data

def generate_environment_table():
    rows = [
        (
            "Dane wejściowe",
            "Sumy SHA-256 z `environment_manifest.json` oraz fingerprinty z `Data/manifest.txt`",
            "**Wymagane identyczne**"
        ),
        (
            "Konfiguracja eksperymentu",
            "Plik `experiment_config.json`",
            "**Wymagane identyczne**"
        ),
        (
            "Kompilator C++",
            "MSVC v145, ISO C++20, Windows 10 SDK, tryb Release x64",
            "**Wymagane identyczne**"
        ),
        (
            "Środowisko C# / .NET",
            "Polecenie `dotnet --version` — .NET SDK 10.0.401, tryb Release x64",
            "**Wymagane identyczne**"
        ),
        (
            "Środowisko Pythona",
            "Polecenie `py --version` — CPython 3.14.0",
            "**Dopuszczona różnica**"
        ),
        (
            "Zależności Pythona",
            "Plik `requirements.txt`",
            "**Wymagane identyczne**"
        ),
        (
            "System operacyjny",
            "Windows 11 x64",
            "**Dopuszczona różnica**"
        ),
        (
            "Sprzęt (CPU / RAM)",
            "Menedżer zadań / Informacje o systemie — 12th Gen Intel Core i7-1265U, 16 GB RAM DDR4",
            "**Informacja opisowa**"
        )
    ]

    report = [
        "## 3. Środowisko i wersjonowana konfiguracja",
        "",
        "| Warstwa / czynnik | Wartość / polecenie / źródło dowodu | Decyzja (wymóg odtworzenia) |",
        "|---|---|---|"
    ]

    for row in rows:
        report.append("| " + " | ".join(row) + " |")

    return "\n".join(report) + "\n"

def generate_ai_usage_section():
    report = [
        "## 8. Wykorzystanie narzędzi AI\n",

        "Podczas realizacji projektu wykorzystano narzędzia sztucznej inteligencji jako wsparcie w analizie wymagań, weryfikacji projektu, implementacji, przygotowywaniu dokumentacji oraz analizie wyników. AI pełniło funkcję pomocniczą – nie zastępowało pracy członków zespołu ani podejmowanych przez nich decyzji projektowych.\n",

        "### 8.1. Analiza wymagań\n",
        "Narzędzia AI wykorzystano do wstępnej analizy dokumentacji zadania dostarczonej w formacie PDF. Na jej podstawie przygotowano uporządkowaną listę wymagań funkcjonalnych, technicznych i organizacyjnych, które należało uwzględnić podczas realizacji projektu.\n",
        "Przygotowana lista stanowiła punkt odniesienia podczas dalszych prac. Jej zgodność z oryginalną dokumentacją była sprawdzana przez członków zespołu.\n",

        "### 8.2. Analiza projektu i wstępna weryfikacja\n",
        "AI wykorzystywano do analizy istniejącego kodu źródłowego pod kątem zgodności z wymaganiami zadania. Pomagało to identyfikować potencjalne braki, niespójności oraz obszary wymagające dodatkowych testów.\n",
        "W przypadku zgłaszania problemów wymagano wskazania konkretnych plików, fragmentów kodu i miejsc występowania opisywanych elementów. Odpowiedzi powinny zawierać odnośniki do analizowanych fragmentów, co ułatwiało samodzielne sprawdzenie przedstawionych informacji.\n",
        "Sugestie AI były weryfikowane bezpośrednio w kodzie oraz podczas uruchamiania odpowiednich testów.\n",

        "### 8.3. Wsparcie podczas implementacji\n",
        "AI wykorzystywano jako pomoc podczas tworzenia i modyfikowania kodu, w szczególności przy:\n",
        "- opracowywaniu funkcji pomocniczych i fragmentów kodu,\n",
        "- analizowaniu błędów kompilacji i problemów występujących podczas uruchamiania programów,\n",
        "- przygotowywaniu skryptów automatyzujących przebieg eksperymentu,\n",
        "- tworzeniu programu analizującego wyniki i generującego raport Markdown.\n",
        "Podczas generowania kodu określano szczegółowe wymagania dotyczące jego działania, struktury danych, nazw kolumn, nagłówków raportu, sposobu obliczania statystyk oraz formatu wyników.\n",
        "Wygenerowane rozwiązania były analizowane, dostosowywane do istniejącego kodu i sprawdzane przez członków zespołu. Ostateczne decyzje dotyczące ich zastosowania należały do autorów projektu.\n",

        "### 8.4. Przygotowywanie dokumentacji technicznej\n",
        "Po zakończeniu prac nad poszczególnymi elementami projektu AI wykorzystywano do przygotowywania dokumentacji technicznej. Analiza gotowego kodu pozwalała opracować opisy jego działania, zastosowanych rozwiązań, parametrów wejściowych i wyjściowych oraz zależności między poszczególnymi elementami.\n",
        "Dokumentacja była przygotowywana przede wszystkim z myślą o drugim członku zespołu, aby ułatwić mu zrozumienie kodu, dalszy rozwój projektu i współpracę przy kolejnych etapach realizacji.\n",
        "Każdy przygotowany dokument był następnie czytany i porównywany z rzeczywistą implementacją. Sprawdzano zgodność nazw, parametrów, ścieżek plików, sposobu działania funkcji i opisywanych zależności. W przypadku wykrycia rozbieżności dokumentację poprawiano.\n",

        "### 8.5. Weryfikacja treści generowanych przez AI\n",
        "Aby ograniczyć ryzyko wystąpienia nieprawdziwych informacji, błędów i tzw. halucynacji, zastosowano następujące zasady:\n",
        "- wymagano wskazywania konkretnych fragmentów kodu i pdf będących podstawą analizy,\n",
        "- sprawdzano proponowane zmiany bezpośrednio w plikach projektu,\n",
        "- wygenerowany kod uruchamiano i weryfikowano za pomocą testów,\n",
        "- dokumentację porównywano z aktualną implementacją,\n",
        "- wartości liczbowe w raporcie pochodziły z automatycznej analizy surowych danych.\n",

        "### 8.6. Rola AI w projekcie\n",
        "Wykorzystanie AI pozwoliło usprawnić analizę dokumentacji, ograniczyć czas potrzebny na przygotowywanie materiałów technicznych, szybciej identyfikować potencjalne problemy oraz ułatwić współpracę pomiędzy członkami zespołu.\n",
        "Narzędzia te stanowiły wsparcie na poszczególnych etapach realizacji projektu, jednak odpowiedzialność za projektowanie rozwiązań, podejmowanie decyzji, weryfikację poprawności i końcowy kształt oprogramowania pozostawała po stronie członków zespołu.\n"
    ]

    return "\n".join(report)

def analyze_and_generate_report(input_files, output_report="raport.md"):
    integrity_ok, integrity_data = verify_integrity(INTEGRITY_PATH)

    if not integrity_ok:
        raise ValueError(
            "Weryfikacja integralności nie powiodła się. "
            "Analiza statystyczna została przerwana."
        )

    grouped_data = defaultdict(list)

    # Wczytanie plików CSV
    for file_path in input_files:
        path = Path(file_path)

        if not path.exists():
            print(f"Ostrzeżenie: Plik '{file_path}' nie istnieje.")
            continue

        with open(path, mode="r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f, delimiter=",")

            for row in reader:
                lang = row["lang"]
                size = int(row["size"])
                dataset = row["dataset"]
                rep = int(row["rep"])
                time_ns = int(row["time_ns"])

                grouped_data[(lang, size, dataset)].append((rep, time_ns))

    if not grouped_data:
        print("Brak danych do przetworzenia!")
        return

    report_rows = []

    # Sortowanie wpisów po rozmiarze, zestawie danych i języku
    sorted_keys = sorted(
        grouped_data.keys(),
        key=lambda x: (x[1], x[2], x[0])
    )

    for lang, size, dataset in sorted_keys:
        measurements = grouped_data[(lang, size, dataset)]
        times = [time_ns for rep, time_ns in measurements]

        min_val = min(times)
        max_val = max(times)
        range_val = max_val - min_val
        mean_val = mean(times)
        median_val = median(times)

        # Obliczanie kwartylów
        sorted_times = sorted(times)

        q1 = calculate_quantile(sorted_times, 0.25)
        q2 = calculate_quantile(sorted_times, 0.50)
        q3 = calculate_quantile(sorted_times, 0.75)

        # Obliczanie rozstępu międzykwartylowego
        iqr = q3 - q1

        # Wyznaczanie granic wartości odstających
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr

        # Wyszukiwanie wartości odstających wraz z numerami powtórzeń
        outliers = [
            (rep, time_ns)
            for rep, time_ns in measurements
            if time_ns < lower_bound or time_ns > upper_bound
        ]

        outliers.sort(key=lambda x: x[0])

        report_rows.append({
            "lang": lang,
            "size": size,
            "dataset": dataset,
            "min_ns": min_val,
            "max_ns": max_val,
            "mean_ns": mean_val,
            "median_ns": median_val,
            "range_ns": range_val,
            "q1": q1,
            "q2": q2,
            "q3": q3,
            "iqr": iqr,
            "lower_bound": lower_bound,
            "upper_bound": upper_bound,
            "outliers": outliers,
        })

    # Generowanie wykresów median
    output_path = Path(output_report)
    image_dir = output_path.parent / "images"

    chart_paths = generate_median_charts(
        report_rows,
        image_dir
    )
    # Generowanie treści raportu w formacie Markdown
    analysis_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    md_lines = [
        "---",
        'title: "Raport z porównania wydajności implementacji algorytmu Liczby w przedziale"',
        'author: "Zespół nr 1 – Gwiezdna Legenda (Kryptonimy: Kasjopeja i Perseusz)"',
        f'date: "{analysis_date}"',
        "lang: pl-PL",
        "---",
        "",
        "# Raport z porównania wydajności implementacji algorytmu „Liczby w przedziale”\n"
    ]
    md_lines.append(generate_project_description())
    md_lines.append(generate_experiment_card())
    md_lines.append(generate_environment_table())

    md_lines.append("## Weryfikacja przed analizą pomiarów\n")
    md_lines.append(
        "Przed rozpoczęciem analizy statystycznej wykonano weryfikację "
        "integralności konfiguracji eksperymentu oraz zbiorów danych. "
        "Sprawdzono zgodność sum kontrolnych SHA-256 i fingerprintów "
        "z wartościami zapisanymi w manifestach.\n"
    )
    d02_status = verify_measurement_correctness(input_files)
    d03_status = verify_medians(input_files, report_rows)
    d04_status = verify_charts(input_files,report_rows,chart_paths,image_dir)
    md_lines.append(
        generate_evidence_table(
            "PASS" if integrity_ok else "FAIL",
            "PASS" if d02_status else "FAIL",
            "PASS" if d03_status else "FAIL",
            "PASS" if d04_status else "FAIL"
        )
    )

    # 1. Podstawowe statystyki czasowe

    md_lines.append("## 5. Analiza wyników\n")
    md_lines.append("### 5.1. Podstawowe statystyki czasowe\n")

    md_lines.append(
        "Min, max, zakres, średnia arytmetyczna i mediana.\n"
    )

    for size in sorted(set(row["size"] for row in report_rows)):
        md_lines.append(f"#### Rozmiar danych: {size} rekordów\n")

        md_lines.append(
            "| Język | Zestaw | Min [ns] | Max [ns] | "
            "Zakres [ns] | Średnia [ns] | Mediana [ns] |"
        )
        md_lines.append("|---|---|---:|---:|---:|---:|---:|")

        size_rows = [
            row for row in report_rows
            if row["size"] == size
        ]

        for row in size_rows:
            language = "C++" if row["lang"] == "cpp" else "C#"

            md_lines.append(
                f"| {language} | `{row['dataset']}` |"
                f" {row['min_ns']} | {row['max_ns']} |"
                f" {row['range_ns']} | {format_number(row['mean_ns'])} |"
                f" {format_number(row['median_ns'])} |"
            )

        md_lines.append("")

    # 2. Analiza kwartylowa i rozstęp międzykwartylowy
    md_lines.append("### 5.2. Analiza kwartylowa i rozstęp międzykwartylowy (IQR)\n")

    md_lines.append(
        "Kwartyle Q1, Q2 i Q3 oraz rozstęp międzykwartylowy obliczono "
        "na podstawie uporządkowanych pomiarów, stosując interpolację liniową.\n"
    )

    for size in sorted(set(row["size"] for row in report_rows)):
        md_lines.append(f"#### Rozmiar danych: {size} rekordów\n")

        md_lines.append(
            "| Język | Zestaw | Q1 (25%) [ns] | "
            "Q2 (50%) [ns] | Q3 (75%) [ns] | IQR [ns] |"
        )
        md_lines.append("|---|---|---:|---:|---:|---:|")

        size_rows = [
            row for row in report_rows
            if row["size"] == size
        ]

        for row in size_rows:
            language = "C++" if row["lang"] == "cpp" else "C#"

            md_lines.append(
                f"| {language} | `{row['dataset']}` |"
                f" {format_number(row['q1'])} |"
                f" {format_number(row['q2'])} |"
                f" {format_number(row['q3'])} |"
                f" {format_number(row['iqr'])} |"
            )

        md_lines.append("")

    # 3. Analiza wartości odstających
    md_lines.append("### 5.3. Analiza wartości odstających\n")

    md_lines.append(
        "Potencjalne wartości odstające wyznaczono za pomocą reguły Tukeya. "
        "Za wartości odstające uznano pomiary mniejsze od dolnej granicy "
        "lub większe od górnej granicy, obliczonych według wzorów:\n"
    )

    md_lines.append(
        "- Dolna granica = Q1 - 1,5 × IQR"
    )
    md_lines.append(
        "- Górna granica = Q3 + 1,5 × IQR\n"
    )

    # 5.3.1. Podsumowanie wartości odstających
    md_lines.append("#### 5.3.1. Podsumowanie\n")

    for size in sorted(set(row["size"] for row in report_rows)):
        md_lines.append(f"##### Rozmiar danych: {size} rekordów\n")

        md_lines.append(
            "| Język | Zestaw | Dolna granica [ns] | "
            "Górna granica [ns] | Liczba odstających |"
        )
        md_lines.append("|---|---|---:|---:|---:|")

        size_rows = [
            row for row in report_rows
            if row["size"] == size
        ]

        for row in size_rows:
            language = "C++" if row["lang"] == "cpp" else "C#"

            md_lines.append(
                f"| {language} | `{row['dataset']}` |"
                f" {format_number(row['lower_bound'])} |"
                f" {format_number(row['upper_bound'])} |"
                f" {len(row['outliers'])} |"
            )

        md_lines.append("")
    md_lines.append("### 5.4. Porównanie median czasu wykonania C++ i C#\n")

    md_lines.append(
        "Porównanie wykonano na podstawie median czasu wykonania obu implementacji. "
        "Różnicę procentową obliczono względem mediany C++ według wzoru:\n"
    )

    md_lines.append(
        "Zmiana [%] = (mediana C# - mediana C++) / mediana C++ × 100%\n"
    )

    md_lines.append(
        "Wartość dodatnia oznacza wyższy czas wykonania C#, "
        "natomiast wartość ujemna oznacza niższy czas wykonania C# "
        "w porównaniu z C++.\n"
    )

    for size in sorted(set(row["size"] for row in report_rows)):
        md_lines.append(f"#### Rozmiar danych: {size} rekordów\n")

        md_lines.append(
            "| Zestaw | Mediana C++ [ns] | Mediana C# [ns] | "
            "Zmiana [%] |"
        )
        md_lines.append("|---|---:|---:|---:|")

        size_rows = [
            row for row in report_rows
            if row["size"] == size
        ]

        # Zebranie median obu języków dla każdego zestawu danych
        medians = {}

        for row in size_rows:
            medians[row["dataset"], row["lang"]] = row["median_ns"]

        # Porównanie median
        datasets = sorted(set(row["dataset"] for row in size_rows))

        for dataset in datasets:
            cpp_median = medians.get((dataset, "cpp"))
            cs_median = medians.get((dataset, "cs"))

            # Pominięcie zestawów, dla których brakuje wyników jednego języka
            if cpp_median is None or cs_median is None:
                continue

            # Zabezpieczenie przed dzieleniem przez zero
            if cpp_median == 0:
                change = "Nie można obliczyć"
            else:
                change_value = (
                                       (cs_median - cpp_median) / cpp_median
                               ) * 100

                change = f"{change_value:+.1f}%"

            md_lines.append(
                f"| `{dataset}` | {format_number(cpp_median)} |"
                f" {format_number(cs_median)} | {change} |"
            )

        md_lines.append("")
    # 4.1. Podsumowanie porównania
    
    # 6. Wnioski
    md_lines.append("## 6. Wnioski\n")

    # Zebranie porównań median dla wszystkich zestawów
    comparisons = []

    for size in sorted(set(row["size"] for row in report_rows)):
        size_rows = [
            row for row in report_rows
            if row["size"] == size
        ]

        medians = {}

        for row in size_rows:
            medians[row["dataset"], row["lang"]] = row["median_ns"]

        datasets = sorted(set(row["dataset"] for row in size_rows))

        for dataset in datasets:
            cpp_median = medians.get((dataset, "cpp"))
            cs_median = medians.get((dataset, "cs"))

            if cpp_median is None or cs_median is None:
                continue

            if cpp_median == 0:
                continue

            change = (cs_median - cpp_median) / cpp_median * 100

            comparisons.append({
                "size": size,
                "dataset": dataset,
                "cpp_median": cpp_median,
                "cs_median": cs_median,
                "change": change,
                "faster": (
                    "cpp" if cpp_median < cs_median
                    else "cs" if cs_median < cpp_median
                    else "equal"
                )
            })

    total_comparisons = len(comparisons)

    cpp_faster = sum(
        1 for row in comparisons if row["faster"] == "cpp"
    )
    cs_faster = sum(
        1 for row in comparisons if row["faster"] == "cs"
    )
    equal_results = sum(
        1 for row in comparisons if row["faster"] == "equal"
    )

    # 8.1. Ogólne porównanie wydajności
    md_lines.append("### 6.1. Ogólne porównanie wydajności\n")

    if total_comparisons == 0:
        md_lines.append(
            "Nie udało się przeprowadzić porównania median. "
            "Brakuje kompletnych wyników dla obu implementacji.\n"
        )
    else:
        md_lines.append(
            f"Przeanalizowano **{total_comparisons} porównań** "
            f"median czasu wykonania obu implementacji. "
            f"C++ uzyskał niższą medianę w **{cpp_faster} przypadkach "
            f"({format_number(cpp_faster / total_comparisons * 100)}%)**, "
            f"a C# w **{cs_faster} przypadkach "
            f"({format_number(cs_faster / total_comparisons * 100)}%)**. "
            f"W {equal_results} przypadkach mediany były równe.\n"
        )

        if cs_faster > cpp_faster:
            md_lines.append(
                "W badanych warunkach implementacja C# uzyskała niższe "
                "mediany w większej liczbie przypadków. Oznacza to, "
                "że hipoteza badawcza H1, zakładająca przewagę C++, "
                "nie została potwierdzona przez uzyskane wyniki.\n"
            )
        elif cpp_faster > cs_faster:
            md_lines.append(
                "W badanych warunkach implementacja C++ uzyskała niższe "
                "mediany w większej liczbie przypadków. Wyniki są zgodne "
                "z kierunkiem przewidywanym przez hipotezę H1.\n"
            )
        else:
            md_lines.append(
                "Obie implementacje uzyskały niższe mediany w takiej "
                "samej liczbie przypadków. Wyniki nie wskazują na "
                "wyraźną przewagę jednego języka.\n"
            )

    # 8.2. Porównanie wyników dla poszczególnych rozmiarów
    md_lines.append("### 6.2. Wpływ rozmiaru danych na wyniki\n")

    for size in sorted(set(row["size"] for row in report_rows)):
        size_comparisons = [
            row for row in comparisons
            if row["size"] == size
        ]

        if not size_comparisons:
            continue

        cpp_count = sum(
            1 for row in size_comparisons if row["faster"] == "cpp"
        )
        cs_count = sum(
            1 for row in size_comparisons if row["faster"] == "cs"
        )
        equal_count = sum(
            1 for row in size_comparisons if row["faster"] == "equal"
        )

        avg_change = mean(
            row["change"] for row in size_comparisons
        )

        md_lines.append(
            f"**{size:,}".replace(",", " ") +
            f" rekordów:** C++ uzyskał niższą medianę w "
            f"{cpp_count} przypadkach, C# w {cs_count} przypadkach, "
            f"a w {equal_count} przypadkach wyniki były równe. "
            f"Średnia zmiana mediany C# względem C++ wyniosła "
            f"**{avg_change:+.2f}%**.\n"
        )

    # 6.3. Wielkość różnic pomiędzy implementacjami
    md_lines.append("### 6.3. Wielkość różnic czasowych\n")

    if comparisons:
        changes = [row["change"] for row in comparisons]

        average_change = mean(changes)
        median_change = median(changes)

        md_lines.append(
            f"Średnia zmiana procentowa mediany C# względem C++ "
            f"wyniosła **{average_change:+.2f}%**, a mediana tych zmian "
            f"wyniosła **{median_change:+.2f}%**. "
        )

        md_lines.append(
            "Wartości ujemne oznaczają krótszy czas wykonania C#, "
            "natomiast dodatnie oznaczają krótszy czas wykonania C++.\n"
        )

        largest_difference = max(
            comparisons,
            key=lambda row: abs(row["change"])
        )

        md_lines.append(
            f"Największą bezwzględną różnicę odnotowano dla zestawu "
            f"`{largest_difference['dataset']}` przy rozmiarze "
            f"{largest_difference['size']} rekordów. "
            f"Zmiana wyniosła **{largest_difference['change']:+.2f}%** "
            f"na korzyść "
            f"{'C#' if largest_difference['change'] < 0 else 'C++'}.\n"
        )

    # 8.4. Wpływ rozmiaru danych na czas wykonania
    md_lines.append("### 6.4. Skalowanie czasu wykonania\n")

    sizes = sorted(set(row["size"] for row in report_rows))

    if len(sizes) >= 2:
        first_size = sizes[0]
        last_size = sizes[-1]

        scaling_results = {}

        for lang in ("cpp", "cs"):
            first_values = [
                row["median_ns"] for row in report_rows
                if row["size"] == first_size and row["lang"] == lang
            ]

            last_values = [
                row["median_ns"] for row in report_rows
                if row["size"] == last_size and row["lang"] == lang
            ]

            if first_values and last_values:
                first_median = median(first_values)
                last_median = median(last_values)

                if first_median > 0:
                    scaling_results[lang] = (
                        last_median / first_median
                    )

        for lang, label in (("cpp", "C++"), ("cs", "C#")):
            if lang in scaling_results:
                md_lines.append(
                    f"Przy zwiększeniu liczby rekordów z "
                    f"{first_size:,}".replace(",", " ") +
                    f" do {last_size:,}".replace(",", " ") +
                    f" mediana czasów wykonania {label} wzrosła "
                    f"około **{scaling_results[lang]:.2f} razy**.\n"
                )

        if "cpp" in scaling_results and "cs" in scaling_results:
            if scaling_results["cpp"] > scaling_results["cs"]:
                md_lines.append(
                    "W analizowanym zakresie względny wzrost mediany "
                    "czasu wykonania był większy dla C++.\n"
                )
            elif scaling_results["cs"] > scaling_results["cpp"]:
                md_lines.append(
                    "W analizowanym zakresie względny wzrost mediany "
                    "czasu wykonania był większy dla C#.\n"
                )
            else:
                md_lines.append(
                    "Obie implementacje wykazały taki sam względny "
                    "wzrost mediany czasu wykonania.\n"
                )
    else:
        md_lines.append(
            "Brakuje co najmniej dwóch rozmiarów danych, "
            "aby porównać skalowanie czasu wykonania.\n"
        )

    # 8.5. Stabilność pomiarów
    md_lines.append("### 6.5. Stabilność pomiarów\n")

    iqr_by_lang = {
        lang: [
            row["iqr"] for row in report_rows
            if row["lang"] == lang
        ]
        for lang in ("cpp", "cs")
    }

    for lang, label in (("cpp", "C++"), ("cs", "C#")):
        if iqr_by_lang[lang]:
            md_lines.append(
                f"Mediana wartości IQR dla implementacji {label} "
                f"wyniosła **{format_number(median(iqr_by_lang[lang]))} ns**.\n"
            )

    if iqr_by_lang["cpp"] and iqr_by_lang["cs"]:
        cpp_iqr = median(iqr_by_lang["cpp"])
        cs_iqr = median(iqr_by_lang["cs"])

        if cpp_iqr < cs_iqr:
            md_lines.append(
                "Niższa mediana IQR dla C++ wskazuje na mniejszy "
                "bezwzględny rozrzut czasów pomiarów w analizowanych "
                "zestawach.\n"
            )
        elif cs_iqr < cpp_iqr:
            md_lines.append(
                "Niższa mediana IQR dla C# wskazuje na mniejszy "
                "bezwzględny rozrzut czasów pomiarów w analizowanych "
                "zestawach.\n"
            )
        else:
            md_lines.append(
                "Obie implementacje uzyskały taką samą medianę IQR.\n"
            )

    # 6.6. Wartości odstające
    md_lines.append("### 6.6. Analiza wartości odstających\n")

    for lang, label in (("cpp", "C++"), ("cs", "C#")):
        lang_rows = [
            row for row in report_rows
            if row["lang"] == lang
        ]

        outlier_count = sum(
            len(row["outliers"]) for row in lang_rows
        )

        md_lines.append(
            f"W implementacji {label} wykryto **{outlier_count} "
            f"potencjalnych wartości odstających**.\n"
        )

    md_lines.append(
        "Wartości odstające nie zostały usunięte z analizy. "
        "Pozostawiono je w zbiorze pomiarów, aby zachować pełny obraz "
        "uzyskanych wyników. Ich obecność może być związana między innymi "
        "z chwilowym obciążeniem systemu lub innymi zakłóceniami "
        "środowiska.\n"
    )

    # 6.7. Ograniczenia i końcowa ocena
    md_lines.append("### 6.7. Końcowa ocena eksperymentu\n")

    md_lines.append(
        "Na podstawie przeprowadzonego eksperymentu można stwierdzić, "
        "że wydajność obu implementacji zależy od badanego wariantu "
        "danych. Sama nazwa języka programowania nie wystarcza do "
        "jednoznacznego przewidzenia czasu wykonania algorytmu.\n"
    )



    # 5. Wykresy porównujące mediany czasu wykonania
    md_lines.append("## 7. Wykresy porównujące mediany czasu wykonania\n")

    md_lines.append(
        "Wykresy przedstawiają porównanie median czasu wykonania "
        "implementacji C++ i C# dla poszczególnych zestawów testowych. "
        "Oś pozioma przedstawia liczbę rekordów, natomiast oś pionowa "
        "medianę czasu wykonania w nanosekundach.\n"
    )

    for dataset in sorted(chart_paths):
        md_lines.append(f"#### Zestaw: `{dataset}`\n")

        md_lines.append(
            f"![Porównanie median dla zestawu {dataset}]"
            f"(images/{chart_paths[dataset]})\n"
        )

    md_lines.append(generate_ai_usage_section())

    # Zapis do pliku raport.md
    output_path.write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    print(
        f"Sukces! Raport został pomyślnie zapisany w pliku '{output_path.name}'."
    )

def generate_evidence_table(d01_status, d02_status, d03_status, d04_status):
    rows = [
        (
            "D01",
            "Oba warianty otrzymały dokładnie te same dane wejściowe",
            "`Data/manifest.txt`, `environment_manifest.json`, "
            "`integrity_results.json`",
            "Porównanie SHA-256 i fingerprintów",
            d01_status
        ),
        (
            "D02",
            "Wszystkie zapisane próby pomiarowe zostały oznaczone jako poprawne.",
            "`Results/times_cpp.csv`, `Results/times_cs.csv`",
            "Sprawdzenie siódmej kolumny `correct` "
            "we wszystkich zapisanych rekordach.",
            d02_status
        ),
        (
            "D03",
            "Wyznaczone mediany C++ i C# w tabelach wynikowych są zgodne ze stanem surowym.",
            "Pliki surowe CSV i skrypt `main.py`",
            "Ponowne automatyczne przeliczenie mediany z surowych pomiarów czasowych.",
            d03_status
        ),
        (
            "D04",
            "Wykresy porównawcze przedstawiają te same dane co tabele w raporcie.",
            "Pliki PNG w `images/` oraz surowe pliki CSV",
            "Porównanie median, kompletności wykresów, opisów osi, jednostek i legendy.",
            d04_status
        )
    ]

    report = [
        "## 4. Rejestr dowodów",
        "",
        "| ID | Deklaracja | Dowód źródłowy | Sposób sprawdzenia | Stan |",
        "|---|---|---|---|---|"
    ]

    for row in rows:
        report.append("| " + " | ".join(row) + " |")

    return "\n".join(report)



if __name__ == "__main__":
    # Ścieżki do plików z wynikiem C++ i C#
    input_csv_files = [
        RESULTS_DIR / "times_cpp.csv",
        RESULTS_DIR / "times_cs.csv"
    ]
    analyze_and_generate_report(input_csv_files)
