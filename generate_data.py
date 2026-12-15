
import hashlib
import json
import subprocess
from pathlib import Path


def get_file_sha256(filepath: Path) -> str:
    """Oblicza skrót SHA-256 pliku z dysku porcjami po 4 KB."""
    sha256_hash = hashlib.sha256()

    with open(filepath, "rb") as file:
        for byte_block in iter(lambda: file.read(4096), b""):
            sha256_hash.update(byte_block)

    return sha256_hash.hexdigest()


def main():
    # Katalog główny projektu, w którym znajduje się ten skrypt
    project_dir = Path(__file__).resolve().parent

    # 1. Szukanie pliku EXE
    exe_path = project_dir / "DataGenerator/x64/Release/DataGenerator.exe"

    if not exe_path.exists():
        exe_path = project_dir / "DataGenerator.exe"

    if not exe_path.exists():
        print("[BŁĄD] Nie odnaleziono pliku DataGenerator.exe!")
        print("Sprawdź, czy projekt został skompilowany w konfiguracji Release x64.")
        return

    # 2. Sprawdzenie pliku konfiguracyjnego
    config_path = project_dir / "experiment_config.json"

    if not config_path.exists():
        print("[BŁĄD] Nie znaleziono pliku experiment_config.json!")
        return

    print(f"Uruchamiam program: {exe_path}...")

    # 3. Uruchomienie generatora C++
    result = subprocess.run(
        [str(exe_path)],
        capture_output=True,
        text=True,
        cwd=project_dir
    )

    if result.stdout.strip():
        print("\n--- KOMUNIKATY PROGRAMU (stdout) ---")
        print(result.stdout)

    # 4. Sprawdzenie wyniku działania generatora
    if result.returncode != 0:
        print(
            f"\n[BŁĄD] Program C++ zgłosił błąd! "
            f"Kod wyjścia: {result.returncode}"
        )

        if result.stderr.strip():
            print("--- TREŚĆ BŁĘDU (stderr) ---")
            print(result.stderr)

        return

    print("\n[SUKCES] Generator C++ zakończył działanie.")

    # 5. Sprawdzenie katalogu z wygenerowanymi danymi
    data_dir = project_dir / "Data"

    if not data_dir.exists():
        print("[BŁĄD] Katalog 'Data' nie istnieje!")
        return

    data_files = sorted(
        file for file in data_dir.glob("*.txt")
        if file.name != "manifest.txt"
    )

    if not data_files:
        print("[BŁĄD] Nie znaleziono plików danych!")
        return

    # 6. Wczytanie identyfikatora eksperymentu
    try:
        with open(config_path, "r", encoding="utf-8") as file:
            config_data = json.load(file)

    except (OSError, json.JSONDecodeError) as error:
        print(f"[BŁĄD] Nie udało się odczytać konfiguracji: {error}")
        return

    exp_id = config_data.get("experiment_id", "PR01")

    # 7. Przygotowanie manifestu środowiska
    manifest_data = {
        "experiment_id": exp_id,
        "config_sha256": get_file_sha256(config_path),
        "data_files_sha256": {}
    }

    for file_path in data_files:
        manifest_data["data_files_sha256"][file_path.name] = (
            get_file_sha256(file_path)
        )

    # 8. Zapis manifestu środowiska
    manifest_output = project_dir / "environment_manifest.json"

    with open(manifest_output, "w", encoding="utf-8") as file:
        json.dump(manifest_data, file, indent=4, ensure_ascii=False)

    print(
        f"\n[OK] Wyliczono SHA-256 dla "
        f"{len(manifest_data['data_files_sha256'])} plików danych."
    )
    print(f"[OK] Zapisano manifest: {manifest_output.name}")


if __name__ == "__main__":
    main()
