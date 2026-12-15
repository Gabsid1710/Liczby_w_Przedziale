
import hashlib
import json
from pathlib import Path


# Katalog główny projektu
PROJECT_DIR = Path(__file__).resolve().parent

CONFIG_PATH = PROJECT_DIR / "experiment_config.json"
ENVIRONMENT_MANIFEST_PATH = PROJECT_DIR / "environment_manifest.json"
DATA_DIR = PROJECT_DIR / "Data"
FINGERPRINT_MANIFEST_PATH = DATA_DIR / "manifest.txt"
RESULT_DIR = PROJECT_DIR / "Results"
RESULT_PATH = RESULT_DIR / "integrity_results.json"

# Stałe algorytmu fingerprint z generatora C++
FINGERPRINT_INITIAL = 1469598103934665603
FINGERPRINT_PRIME = 1099511628211

MASK_32 = 0xFFFFFFFF
MASK_64 = 0xFFFFFFFFFFFFFFFF


def get_file_sha256(filepath: Path) -> str:
    """Oblicza sumę kontrolną SHA-256 pliku."""

    sha256_hash = hashlib.sha256()

    with open(filepath, "rb") as file:
        for block in iter(lambda: file.read(4096), b""):
            sha256_hash.update(block)

    return sha256_hash.hexdigest()


def calculate_fingerprint(filepath: Path) -> int:
    """
    Oblicza fingerprint zgodnie z algorytmem używanym
    w generatorze C++.
    """

    result = FINGERPRINT_INITIAL

    with open(filepath, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            # Pominięcie pustych linii i nagłówków zestawów
            if not line or line.startswith("#"):
                continue

            parts = line.split(",")

            if len(parts) != 2:
                raise ValueError(
                    f"Niepoprawny format danych w linii {line_number}"
                )

            try:
                record_id = int(parts[0])
                value = int(parts[1])
            except ValueError:
                raise ValueError(
                    f"Niepoprawne liczby w linii {line_number}"
                )

            # Odpowiednik static_cast<uint32_t> w C++
            record_id &= MASK_32
            value &= MASK_32

            result ^= record_id
            result = (result * FINGERPRINT_PRIME) & MASK_64

            result ^= value
            result = (result * FINGERPRINT_PRIME) & MASK_64

    return result


def read_fingerprint_manifest(filepath: Path):
    """Odczytuje fingerprinty zapisane przez generator C++."""

    fingerprints = {}
    errors = {}

    if not filepath.exists():
        return fingerprints, {"manifest.txt": "Brak pliku manifest.txt"}

    with open(filepath, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if not line:
                continue

            parts = line.split(";")

            if len(parts) != 2:
                errors[f"linia_{line_number}"] = (
                    "Niepoprawny format wpisu w manifeście"
                )
                continue

            filename, fingerprint_value = parts

            try:
                fingerprint_value = int(fingerprint_value)
            except ValueError:
                errors[filename] = "Niepoprawna wartość fingerprintu"
                continue

            if filename in fingerprints:
                errors[filename] = "Powielony wpis w manifeście"
                continue

            fingerprints[filename] = fingerprint_value

    return fingerprints, errors


def compare_values(expected, actual):
    """Porównuje wartości i zwraca status kontroli."""

    if expected is None:
        return "ERROR"

    if actual is None:
        return "ERROR"

    return "PASS" if expected == actual else "FAIL"


def main():

    results = {
        "verification_status": "ERROR",
        "experiment_id": None,
        "config_sha256": {},
        "datasets": {},
        "manifest_errors": []
    }

    # 1. Odczyt konfiguracji i manifestu środowiska

    config = None
    environment_manifest = None

    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as file:
            config = json.load(file)

    except (OSError, json.JSONDecodeError) as error:
        results["manifest_errors"].append(
            f"Nie można odczytać konfiguracji: {error}"
        )

    try:
        with open(
            ENVIRONMENT_MANIFEST_PATH, "r", encoding="utf-8"
        ) as file:
            environment_manifest = json.load(file)

    except (OSError, json.JSONDecodeError) as error:
        results["manifest_errors"].append(
            f"Nie można odczytać manifestu środowiska: {error}"
        )

    if environment_manifest:
        results["experiment_id"] = (
            environment_manifest.get("experiment_id")
        )

    # 2. Weryfikacja SHA-256 konfiguracji

    expected_config_hash = (
        environment_manifest.get("config_sha256")
        if environment_manifest else None
    )

    actual_config_hash = None

    if CONFIG_PATH.exists():
        try:
            actual_config_hash = get_file_sha256(CONFIG_PATH)
        except OSError as error:
            results["manifest_errors"].append(
                f"Błąd odczytu konfiguracji: {error}"
            )

    results["config_sha256"] = {
        "expected": expected_config_hash,
        "actual": actual_config_hash,
        "status": compare_values(
            expected_config_hash,
            actual_config_hash
        )
    }

    # 3. Odczyt fingerprintów z manifestu generatora

    expected_fingerprints, fingerprint_errors = (
        read_fingerprint_manifest(FINGERPRINT_MANIFEST_PATH)
    )

    # 4. Ustalenie plików wymagających weryfikacji

    expected_hashes = (
        environment_manifest.get("data_files_sha256", {})
        if environment_manifest else {}
    )

    filenames = set(expected_hashes)
    filenames.update(expected_fingerprints)
    filenames.update(
        name for name in fingerprint_errors
        if name != "manifest.txt" and not name.startswith("linia_")
    )

    if config is not None:
        for size in config.get("sizes", []):
            filenames.add(f"data_{size}.txt")

    # 5. Weryfikacja poszczególnych zestawów danych

    for filename in sorted(filenames):

        filepath = DATA_DIR / filename

        expected_sha = expected_hashes.get(filename)
        expected_fingerprint = expected_fingerprints.get(filename)

        actual_sha = None
        actual_fingerprint = None

        sha_error = None
        fingerprint_error = None

        if filename in fingerprint_errors:
            fingerprint_error = fingerprint_errors[filename]

        if not filepath.is_file():
            sha_error = "Brak pliku danych"
            fingerprint_error = "Brak pliku danych"

        else:
            # Kontrola SHA-256
            try:
                actual_sha = get_file_sha256(filepath)
            except OSError as error:
                sha_error = str(error)

            # Kontrola fingerprintu
            try:
                actual_fingerprint = calculate_fingerprint(filepath)
            except (OSError, ValueError) as error:
                fingerprint_error = str(error)

        sha_status = (
            "ERROR" if sha_error
            else compare_values(expected_sha, actual_sha)
        )

        fingerprint_status = (
            "ERROR" if fingerprint_error
            else compare_values(
                expected_fingerprint,
                actual_fingerprint
            )
        )

        results["datasets"][filename] = {
            "sha256": {
                "expected": expected_sha,
                "actual": actual_sha,
                "status": sha_status,
                "error": sha_error
            },
            "fingerprint": {
                "expected": expected_fingerprint,
                "actual": actual_fingerprint,
                "status": fingerprint_status,
                "error": fingerprint_error
            }
        }

    # 6. Uwzględnienie błędów manifestu fingerprintów

    for name, error in fingerprint_errors.items():
        if name == "manifest.txt" or name.startswith("linia_"):
            results["manifest_errors"].append(
                f"{name}: {error}"
            )

    # 7. Wyznaczenie ogólnego statusu weryfikacji

    statuses = [results["config_sha256"]["status"]]

    for dataset in results["datasets"].values():
        statuses.append(dataset["sha256"]["status"])
        statuses.append(dataset["fingerprint"]["status"])

    if results["manifest_errors"]:
        statuses.append("ERROR")

    if "FAIL" in statuses:
        results["verification_status"] = "FAIL"
    elif "ERROR" in statuses:
        results["verification_status"] = "ERROR"
    else:
        results["verification_status"] = "PASS"

    # 8. Zapis wyników weryfikacji

    RESULT_DIR.mkdir(parents=True, exist_ok=True)

    with open(RESULT_PATH, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    # 9. Wyświetlenie podsumowania

    print("\n========== WERYFIKACJA INTEGRALNOŚCI ==========\n")

    print(
        f"SHA-256 konfiguracji: "
        f"{results['config_sha256']['status']}"
    )

    for filename, dataset in results["datasets"].items():

        print(f"\n{filename}")

        print(
            f"  SHA-256:    {dataset['sha256']['status']}"
        )

        print(
            f"  Fingerprint: {dataset['fingerprint']['status']}"
        )

    for error in results["manifest_errors"]:
        print(f"\n[ERROR] {error}")

    print("\n===============================================")
    print(
        f"WYNIK WERYFIKACJI: {results['verification_status']}"
    )
    print(f"Zapisano raport: {RESULT_PATH.name}")
    print("===============================================")


if __name__ == "__main__":
    main()
