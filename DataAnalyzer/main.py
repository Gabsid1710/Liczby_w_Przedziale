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
                label="C++"
            )

        if any(value is not None for value in cs_medians):
            ax.plot(
                x_positions,
                cs_medians,
                marker="o",
                linewidth=2,
                label="C#"
            )

        ax.set_title(f"Porównanie median czasu wykonania – {dataset}")
        ax.set_xlabel("Liczba rekordów")
        ax.set_ylabel("Mediana czasu wykonania [ns]")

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
        "## 2. Środowisko i wersjonowana konfiguracja",
        "",
        "| Warstwa / czynnik | Wartość / polecenie / źródło dowodu | Decyzja (wymóg odtworzenia) |",
        "|---|---|---|"
    ]

    for row in rows:
        report.append("| " + " | ".join(row) + " |")

    return "\n".join(report) + "\n"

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

    md_lines = []
    md_lines.append("# Raport z analizy wydajności benchmarku\n")
    md_lines.append(f"**Data analizy:** `{analysis_date}`\n")

    md_lines.append(generate_environment_table())

    md_lines.append("## Weryfikacja przed analizą pomiarów\n")
    md_lines.append(
        "Przed rozpoczęciem analizy statystycznej wykonano weryfikację "
        "integralności konfiguracji eksperymentu oraz zbiorów danych. "
        "Sprawdzono zgodność sum kontrolnych SHA-256 i fingerprintów "
        "z wartościami zapisanymi w manifestach.\n"
    )

    md_lines.append(
        generate_evidence_table(
            "PASS" if integrity_ok else "FAIL"
        )
    )

    # 1. Podstawowe statystyki czasowe
    md_lines.append("### 1. Podstawowe statystyki czasowe\n")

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
    md_lines.append("### 2. Analiza kwartylowa i rozstęp międzykwartylowy (IQR)\n")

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
    md_lines.append("### 3. Analiza wartości odstających\n")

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

    # 3.1. Podsumowanie wartości odstających
    md_lines.append("#### 3.1. Podsumowanie\n")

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
    md_lines.append("### 4. Porównanie median czasu wykonania C++ i C#\n")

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
    cpp_faster = 0
    cs_faster = 0
    equal_results = 0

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

            if cpp_median < cs_median:
                cpp_faster += 1
            elif cs_median < cpp_median:
                cs_faster += 1
            else:
                equal_results += 1

    total_comparisons = cpp_faster + cs_faster + equal_results

    md_lines.append("#### 4.1. Wniosek\n")
    if cpp_faster > cs_faster:
        conclusion = (
            f"Implementacja C++ była szybsza w **{cpp_faster} z "
            f"{total_comparisons} przypadków** "
            f"({format_number(cpp_faster / total_comparisons * 100)}%). "
            f"Implementacja C# uzyskała niższą medianę w {cs_faster} "
            f"przypadkach, a w {equal_results} przypadkach mediany były równe."
        )

    elif cs_faster > cpp_faster:
        conclusion = (
            f"Implementacja C# była szybsza w **{cs_faster} z "
            f"{total_comparisons} przypadków** "
            f"({format_number(cs_faster / total_comparisons * 100)}%). "
            f"Implementacja C++ uzyskała niższą medianę w {cpp_faster} "
            f"przypadkach, a w {equal_results} przypadkach mediany były równe."
        )

    else:
        conclusion = (
            f"Obie implementacje uzyskały niższą medianę w takiej samej "
            f"liczbie przypadków ({cpp_faster}). "
            f"W {equal_results} przypadkach mediany były równe."
        )

    md_lines.append(conclusion + "\n")


    # 5. Wykresy porównujące mediany czasu wykonania
    md_lines.append("### 5. Wykresy porównujące mediany czasu wykonania\n")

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



    # Zapis do pliku raport.md
    output_path.write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    print(
        f"Sukces! Raport został pomyślnie zapisany w pliku '{output_path.name}'."
    )

def generate_evidence_table(d01_status):
    rows = [
        (
            "D01",
            "Oba warianty otrzymały dokładnie te same dane wejściowe",
            "`Data/manifest.txt`, `environment_manifest.json`, "
            "`integrity_results.json`",
            "Porównanie SHA-256 i fingerprintów",
            d01_status
        )
    ]

    report = [
        "## 5. Rejestr dowodów",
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
