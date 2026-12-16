#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
benchmark.py - jedno polecenie, ktore wykonuje caly pipeline projektu:

  1. Srodowisko        sprawdza narzedzia i zapisuje informacje o sprzecie/wersjach
  2. Walidacja danych  validate_data.py (SHA-256 + fingerprint) -> musi byc PASS
  3. Testy C++         kompilacja (Release x64) + testy jednostkowe/integracyjne/negatywne
  4. Testy C#          dotnet test (Release)
  5. Program C++       pomiar -> Results/times_cpp.csv
  6. Program C#        pomiar -> Results/times_cs.csv
  7. Kontrola CSV      struktura, liczba powtorzen i wyniki porownane z NIEZALEZNYM
                       obliczeniem w Pythonie wprost z plikow Data/
  8. Analiza           DataAnalyzer/main.py -> Raport.md (w glownym folderze repo)

Pierwszy blad zatrzymuje pipeline (kolejne kroki sie nie wykonuja).

Uzycie (z glownego folderu repo):
    python benchmark.py
    python benchmark.py --reps 200

Pelny log: Results/benchmark_run.log, srodowisko: Results/benchmark_environment.json
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import time
import traceback
from datetime import datetime
from pathlib import Path

# ----------------------------------------------------------------------------
# Sciezki (wzgledem folderu, w ktorym lezy ten skrypt = glowny folder repo)
# ----------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "Data"
RESULTS_DIR = ROOT / "Results"
CONFIG_PATH = ROOT / "experiment_config.json"
VALIDATOR = ROOT / "validate_data.py"
INTEGRITY_PATH = RESULTS_DIR / "integrity_results.json"
ANALYZER = ROOT / "DataAnalyzer" / "main.py"
CPP_DIR = ROOT / "Liczby_w_Przedziale"
CS_DIR = ROOT / "Liczby_w_przedziale_c#"

CSV_CPP = RESULTS_DIR / "times_cpp.csv"
CSV_CS = RESULTS_DIR / "times_cs.csv"
LOG_PATH = RESULTS_DIR / "benchmark_run.log"
ENV_PATH = RESULTS_DIR / "benchmark_environment.json"
FINAL_REPORT = ROOT / "Raport.md"

CSV_HEADER = ["lang", "size", "dataset", "rep", "time_ns", "result_count", "correct"]
DEFAULT_REPS = 200
IGNORED_DIRS = {"bin", "obj", "x64", "x86", ".vs", "Debug", "Release"}


class PipelineError(Exception):
    """Blad, ktory zatrzymuje pipeline (komunikat jest pokazywany uzytkownikowi)."""


# ----------------------------------------------------------------------------
# Log, uruchamianie procesow, kroki
# ----------------------------------------------------------------------------
class Logger:
    def __init__(self) -> None:
        self.lines: list[str] = []

    def write(self, msg: str = "") -> None:
        print(msg, flush=True)
        self.lines.append(msg)

    def save(self) -> None:
        try:
            RESULTS_DIR.mkdir(parents=True, exist_ok=True)
            LOG_PATH.write_text("\n".join(self.lines) + "\n", encoding="utf-8")
        except OSError:
            pass


LOG = Logger()
STEPS: list[tuple[str, str, float]] = []


class Step:
    """Naglowek kroku + pomiar czasu + wpis do podsumowania."""

    def __init__(self, name: str) -> None:
        self.name = name

    def __enter__(self) -> "Step":
        LOG.write()
        LOG.write("=" * 72)
        LOG.write(f"[{len(STEPS) + 1}] {self.name}")
        LOG.write("=" * 72)
        self.t0 = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        STEPS.append((self.name, "OK" if exc_type is None else "BŁĄD", time.perf_counter() - self.t0))
        return False


def skipped(name: str) -> None:
    STEPS.append((name, "POMINIĘTO", 0.0))


def child_env() -> dict[str, str]:
    env = dict(os.environ)
    env.update({
        "PYTHONIOENCODING": "utf-8",   # polskie znaki w komunikatach skryptow Pythona
        "PYTHONUTF8": "1",
        "MPLBACKEND": "Agg",           # matplotlib bez okien
        "DOTNET_CLI_UI_LANGUAGE": "en",  # angielskie komunikaty dotnet (latwiejszy parsing)
        "VSLANG": "1033",
        "DOTNET_NOLOGO": "1",
        "DOTNET_CLI_TELEMETRY_OPTOUT": "1",
    })
    return env


def run(cmd: list, cwd: Path | None = None) -> tuple[int, str]:
    """Uruchamia proces, wypisuje jego wyjscie na zywo i do logu."""
    cmd = [str(c) for c in cmd]
    LOG.write("$ " + " ".join(cmd))
    try:
        proc = subprocess.Popen(
            cmd, cwd=str(cwd) if cwd else None, env=child_env(),
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, encoding="utf-8", errors="replace",
        )
    except OSError as exc:
        raise PipelineError(f"Nie można uruchomić „{cmd[0]}”: {exc}")
    out: list[str] = []
    assert proc.stdout is not None
    for line in proc.stdout:
        line = line.rstrip("\r\n")
        out.append(line)
        LOG.write("    " + line)
    proc.wait()
    return proc.returncode, "\n".join(out)


def capture_version(cmd: list[str]) -> str | None:
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=30,
                             encoding="utf-8", errors="replace", env=child_env())
        text = (res.stdout or res.stderr or "").strip().splitlines()
        return text[0].strip() if text else None
    except (OSError, subprocess.SubprocessError):
        return None


# ----------------------------------------------------------------------------
# Informacje o srodowisku
# ----------------------------------------------------------------------------
def cpu_name() -> str:
    try:
        if os.name == "nt":
            import winreg  # type: ignore
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
                                r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as key:
                return str(winreg.QueryValueEx(key, "ProcessorNameString")[0]).strip()
        cpuinfo = Path("/proc/cpuinfo")
        if cpuinfo.exists():
            for line in cpuinfo.read_text(encoding="utf-8", errors="replace").splitlines():
                if line.lower().startswith("model name"):
                    return line.split(":", 1)[1].strip()
    except Exception:
        pass
    return platform.processor() or "brak danych"


def ram_gb() -> float | None:
    try:
        if os.name == "nt":
            import ctypes

            class MemStatus(ctypes.Structure):
                _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                            ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                            ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                            ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                            ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]

            status = MemStatus()
            status.dwLength = ctypes.sizeof(MemStatus)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status))  # type: ignore
            return round(status.ullTotalPhys / 2 ** 30, 1)
        meminfo = Path("/proc/meminfo")
        if meminfo.exists():
            for line in meminfo.read_text().splitlines():
                if line.startswith("MemTotal"):
                    return round(int(line.split()[1]) / 2 ** 20, 1)
    except Exception:
        pass
    return None


def find_msbuild() -> str | None:
    """MSBuild z Visual Studio (Windows) - przez PATH lub vswhere."""
    if os.name != "nt":
        return None
    found = shutil.which("msbuild")
    if found:
        return found
    program_files = os.environ.get("ProgramFiles(x86)") or os.environ.get("ProgramFiles")
    if program_files:
        vswhere = Path(program_files) / "Microsoft Visual Studio" / "Installer" / "vswhere.exe"
        if vswhere.exists():
            try:
                res = subprocess.run(
                    [str(vswhere), "-latest", "-products", "*", "-requires",
                     "Microsoft.Component.MSBuild", "-prerelease", "-find", r"MSBuild\**\Bin\MSBuild.exe"],
                    capture_output=True, text=True, timeout=60, encoding="utf-8", errors="replace")
                for line in res.stdout.splitlines():
                    if line.strip() and Path(line.strip()).exists():
                        return line.strip()
            except (OSError, subprocess.SubprocessError):
                pass
    return None


def find_cxx() -> str | None:
    return shutil.which("g++") or shutil.which("clang++")


def check_environment(reps: int) -> dict:
    LOG.write(f"Data uruchomienia: {datetime.now():%Y-%m-%d %H:%M:%S}")
    LOG.write(f"Katalog repo:      {ROOT}")

    missing = [str(p.relative_to(ROOT)) for p in
               (VALIDATOR, ANALYZER, CONFIG_PATH, DATA_DIR, CPP_DIR, CS_DIR) if not p.exists()]
    if missing:
        raise PipelineError("Brakuje elementów repozytorium: " + ", ".join(missing)
                            + ".\nUruchom skrypt z głównego folderu repo (tam, gdzie leży benchmark.py).")

    try:
        import matplotlib  # noqa: F401
        mpl_version = matplotlib.__version__
    except ImportError:
        raise PipelineError("Brak biblioteki matplotlib (potrzebna analizatorowi).\n"
                            "Zainstaluj:  python -m pip install -r requirements.txt")

    dotnet = shutil.which("dotnet")
    if not dotnet:
        raise PipelineError("Nie znaleziono polecenia „dotnet” (potrzebne do testów i programu C#).\n"
                            "Zainstaluj .NET SDK: https://dotnet.microsoft.com/download")

    msbuild = find_msbuild()
    cxx = find_cxx()
    if not msbuild and not cxx:
        raise PipelineError("Nie znaleziono kompilatora C++ (MSBuild z Visual Studio lub g++/clang++).")

    info = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "os": platform.platform(),
        "cpu": cpu_name(),
        "logical_cores": os.cpu_count(),
        "ram_gb": ram_gb(),
        "python": sys.version.split()[0],
        "matplotlib": mpl_version,
        "dotnet_sdk": capture_version([dotnet, "--version"]),
        "cpp_toolchain": "MSBuild (Release, x64)" if msbuild else f"{Path(cxx).name} -O2 -std=c++20",
        "msbuild": capture_version([msbuild, "-version", "-nologo"]) if msbuild else None,
        "cxx": capture_version([cxx, "--version"]) if (cxx and not msbuild) else None,
        "repetitions": reps,
    }
    for key, value in info.items():
        LOG.write(f"{key:>15}: {value}")
    if not msbuild:
        LOG.write("UWAGA: brak MSBuild, C++ zostanie skompilowany przez g++/clang++ "
                  "(czasy mogą różnić się od budowy w Visual Studio).")

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    ENV_PATH.write_text(json.dumps(info, indent=4, ensure_ascii=False), encoding="utf-8")
    info["_msbuild_path"] = msbuild
    info["_cxx_path"] = cxx
    info["_dotnet_path"] = dotnet
    return info


# ----------------------------------------------------------------------------
# Wykrywanie projektow
# ----------------------------------------------------------------------------
def _projects(base: Path, pattern: str) -> list[Path]:
    return sorted(p for p in base.rglob(pattern)
                  if not any(part in IGNORED_DIRS for part in p.relative_to(base).parts[:-1]))


def find_project_pair(base: Path, pattern: str, label: str) -> tuple[Path, Path]:
    """Zwraca (projekt programu, projekt testow); testy rozpoznaje po 'test' w nazwie."""
    projects = _projects(base, pattern)
    tests = [p for p in projects if "test" in p.stem.lower()]
    mains = [p for p in projects if "test" not in p.stem.lower()]
    if len(mains) != 1 or len(tests) != 1:
        found = ", ".join(str(p.relative_to(ROOT)) for p in projects) or "nic"
        raise PipelineError(f"{label}: oczekiwano dokładnie jednego projektu programu i jednego projektu "
                            f"testów w {base.name}, znaleziono: {found}")
    return mains[0], tests[0]


def vcxproj_sources(project: Path) -> list[Path]:
    text = project.read_text(encoding="utf-8-sig", errors="replace")
    return [project.parent / m for m in re.findall(r'<ClCompile\s+Include="([^"]+)"', text)]


EXE = ".exe" if os.name == "nt" else ""


# ----------------------------------------------------------------------------
# C++: kompilacja i testy
# ----------------------------------------------------------------------------
def build_cpp(info: dict, workdir: Path) -> tuple[Path, Path]:
    main_proj, test_proj = find_project_pair(CPP_DIR, "*.vcxproj", "C++")
    out_dir = workdir / "cpp"
    out_dir.mkdir(parents=True, exist_ok=True)
    main_exe = out_dir / (main_proj.stem + EXE)
    test_exe = out_dir / (test_proj.stem + EXE)

    msbuild = info.get("_msbuild_path")
    if msbuild:
        LOG.write(f"Kompilacja MSBuild: {msbuild}")
        for proj in (main_proj, test_proj):
            code, _ = run([msbuild, proj, "/nologo", "/v:minimal", "/m",
                           "/p:Configuration=Release", "/p:Platform=x64",
                           f"/p:OutDir={out_dir.as_posix()}/"])
            if code != 0:
                raise PipelineError(f"Kompilacja {proj.name} (MSBuild) nie powiodła się.")
    else:
        cxx = info["_cxx_path"]
        LOG.write(f"Kompilacja kompilatorem: {cxx}")
        for proj, exe in ((main_proj, main_exe), (test_proj, test_exe)):
            sources = vcxproj_sources(proj)
            if not sources or not all(s.exists() for s in sources):
                raise PipelineError(f"Nie można ustalić plików źródłowych z {proj.name}.")
            code, _ = run([cxx, "-std=c++20", "-O2", *sources, "-o", exe])
            if code != 0:
                raise PipelineError(f"Kompilacja {proj.name} nie powiodła się.")

    for exe in (main_exe, test_exe):
        if not exe.exists():
            raise PipelineError(f"Po kompilacji brak pliku {exe.name} (oczekiwano w {exe.parent}).")
    return main_exe, test_exe


def run_cpp_tests(test_exe: Path) -> None:
    code, out = run([test_exe], cwd=test_exe.parent)
    m = re.search(r"Wynik:\s*(\d+)\s+zaliczonych,\s*(\d+)\s+niezaliczonych", out)
    if not m:
        raise PipelineError("Testy C++: nie znaleziono podsumowania w wyjściu programu testowego.")
    passed, failed = int(m.group(1)), int(m.group(2))
    if code != 0 or failed != 0 or passed == 0:
        raise PipelineError(f"Testy C++ NIE przeszły: zaliczone {passed}, niezaliczone {failed}, kod wyjścia {code}.")
    LOG.write(f">>> Testy C++: {passed} zaliczonych, 0 niezaliczonych")


# ----------------------------------------------------------------------------
# C#: testy, budowa, uruchomienie
# ----------------------------------------------------------------------------
def run_cs_tests(info: dict, tests_proj: Path) -> None:
    code, out = run([info["_dotnet_path"], "test", tests_proj, "-c", "Release", "--nologo"], cwd=CS_DIR)
    if code != 0:
        raise PipelineError("Testy C# NIE przeszły (szczegóły wyżej i w Results/benchmark_run.log).")
    totals = [int(x) for x in re.findall(r"total:\s*(\d+)", out, flags=re.IGNORECASE)]
    fails = [int(x) for x in re.findall(r"failed:\s*(\d+)", out, flags=re.IGNORECASE)]
    if totals and sum(totals) == 0:
        raise PipelineError("Testy C#: uruchomiono 0 testów (sprawdź odwołanie do projektu programu).")
    if fails and sum(fails) > 0:
        raise PipelineError(f"Testy C#: niezaliczone: {sum(fails)}.")
    LOG.write(">>> Testy C#: zakończone powodzeniem" + (f" ({sum(totals)} testów)" if totals else ""))


def build_cs(info: dict, main_proj: Path) -> None:
    code, _ = run([info["_dotnet_path"], "build", main_proj, "-c", "Release", "--nologo"], cwd=CS_DIR)
    if code != 0:
        raise PipelineError("Kompilacja programu C# (Release) nie powiodła się.")


# ----------------------------------------------------------------------------
# Walidacja danych (validate_data.py)
# ----------------------------------------------------------------------------
def step_validate() -> None:
    started = time.time()
    code, _ = run([sys.executable, VALIDATOR], cwd=ROOT)
    if code != 0:
        raise PipelineError(f"validate_data.py zakończył się błędem (kod {code}).")
    # validate_data.py zawsze konczy sie kodem 0, wiec wynik czytamy z pliku JSON
    if not INTEGRITY_PATH.exists() or INTEGRITY_PATH.stat().st_mtime < started - 2:
        raise PipelineError("validate_data.py nie zapisał świeżego pliku Results/integrity_results.json.")
    data = json.loads(INTEGRITY_PATH.read_text(encoding="utf-8"))
    status = data.get("verification_status")
    if status != "PASS":
        hint = ""
        datasets = data.get("datasets", {}).values()
        sha_failed = data.get("config_sha256", {}).get("status") == "FAIL" or any(
            d.get("sha256", {}).get("status") == "FAIL" for d in datasets)
        fingerprints_ok = all(d.get("fingerprint", {}).get("status") == "PASS" for d in datasets)
        if sha_failed and fingerprints_ok:
            hint = ("\nPodpowiedź: sumy SHA-256 się nie zgadzają, a fingerprinty danych tak. To zwykle różnica "
                    "końców linii (LF/CRLF) w Data/*.txt i experiment_config.json, a manifest ma sumy dla CRLF "
                    "(Windows). Dodaj do repo plik .gitattributes (wymusza CRLF dla tych plików) i sklonuj repo od nowa.")
        raise PipelineError(f"Weryfikacja danych: {status}. Dane różnią się od wygenerowanych, "
                            f"więc pomiary byłyby bezwartościowe.\nSzczegóły: Results/integrity_results.json{hint}")
    LOG.write(f">>> Dane zgodne z wygenerowanymi (verification_status = {status})")


# ----------------------------------------------------------------------------
# Kontrola CSV z niezaleznym "wyrocznia" policzona wprost z Data/
# ----------------------------------------------------------------------------
def load_config() -> dict:
    try:
        return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise PipelineError(f"Nie można odczytać experiment_config.json: {exc}")


def compute_expected(config: dict) -> dict[tuple[int, str], tuple[int, int]]:
    """(rozmiar, zestaw) -> (liczba rekordow, liczba trafien) policzone niezaleznie od programow."""
    intervals = {i["name"]: (int(i["min"]), int(i["max"])) for i in config["intervals"]}
    expected: dict[tuple[int, str], tuple[int, int]] = {}
    for size in config["sizes"]:
        path = DATA_DIR / f"data_{size}.txt"
        if not path.is_file():
            raise PipelineError(f"Brak pliku danych: {path.name}")
        name: str | None = None
        lo = hi = total = hits = 0
        with path.open(encoding="utf-8") as fh:
            for raw in fh:
                line = raw.strip()
                if not line:
                    continue
                if line.startswith("#"):
                    if name is not None:
                        expected[(int(size), name)] = (total, hits)
                    name = line.partition("Dataset:")[2].strip() if "Dataset:" in line else None
                    total = hits = 0
                    if name is not None:
                        kind = name.rsplit("_", 1)[-1]
                        if kind not in intervals:
                            raise PipelineError(f"Nieznany typ przedziału „{kind}” w zestawie {name}.")
                        lo, hi = intervals[kind]
                    continue
                if name is None:
                    continue
                _, _, value = line.partition(",")
                v = int(value)
                total += 1
                if lo <= v <= hi:
                    hits += 1
        if name is not None:
            expected[(int(size), name)] = (total, hits)
    return expected


def check_csv(path: Path, lang: str, reps: int,
              expected: dict[tuple[int, str], tuple[int, int]]) -> tuple[int, int]:
    if not path.is_file() or path.stat().st_size == 0:
        raise PipelineError(f"Program {lang} nie utworzył pliku {path.name}.")
    groups: dict[tuple[int, str], list[tuple[int, int, int]]] = {}
    rows = 0
    with path.open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.reader(fh)
        header = next(reader, None)
        if header != CSV_HEADER:
            raise PipelineError(f"{path.name}: zły nagłówek {header}, oczekiwano {CSV_HEADER}.")
        for line_no, row in enumerate(reader, start=2):
            if len(row) != 7 or row[0] != lang:
                raise PipelineError(f"{path.name}, linia {line_no}: nieprawidłowy wiersz {row}.")
            try:
                size, rep, time_ns, count = int(row[1]), int(row[3]), int(row[4]), int(row[5])
            except ValueError:
                raise PipelineError(f"{path.name}, linia {line_no}: nieliczbowe pole w wierszu {row}.")
            if time_ns < 0:
                raise PipelineError(f"{path.name}, linia {line_no}: ujemny czas.")
            groups.setdefault((size, row[2]), []).append((rep, time_ns, count))
            rows += 1

    if set(groups) != set(expected):
        brak = sorted(set(expected) - set(groups))[:5]
        nadmiar = sorted(set(groups) - set(expected))[:5]
        raise PipelineError(f"{path.name}: zestawy w CSV nie zgadzają się z danymi. "
                            f"Brakuje: {brak}, nadmiarowe: {nadmiar}.")
    for key, items in groups.items():
        size, dataset = key
        total, hits = expected[key]
        label = f"{path.name}: {dataset} ({size})"
        if size != total:
            raise PipelineError(f"{label}: kolumna size={size}, a w danych jest {total} rekordów.")
        if sorted(r for r, _, _ in items) != list(range(reps)):
            raise PipelineError(f"{label}: oczekiwano powtórzeń 0..{reps - 1}, jest {len(items)} wierszy "
                                f"(odrzucone próby lub inna liczba powtórzeń).")
        counts = {c for _, _, c in items}
        if counts != {hits}:
            raise PipelineError(f"{label}: result_count={sorted(counts)}, a niezależne obliczenie "
                                f"z pliku danych daje {hits}.")
    return rows, len(groups)


# ----------------------------------------------------------------------------
# Analiza i Raport.md
# ----------------------------------------------------------------------------
def step_analyze() -> None:
    # main.py zapisuje "raport.md" i folder "images" w katalogu roboczym -> uruchamiamy z korzenia repo
    old = {p.name: p.read_bytes() for p in ROOT.iterdir() if p.is_file() and p.name.lower() == "raport.md"}
    try:
        for name in old:
            (ROOT / name).unlink()
    except OSError as exc:
        raise PipelineError(f"Nie można zastąpić starego raportu ({exc}). Zamknij plik Raport.md w edytorze.")

    def restore() -> None:
        for p in ROOT.iterdir():
            if p.is_file() and p.name.lower() == "raport.md":
                p.unlink()
        for name, content in old.items():
            (ROOT / name).write_bytes(content)

    code, _ = run([sys.executable, ANALYZER], cwd=ROOT)
    produced = [p for p in ROOT.iterdir() if p.is_file() and p.name.lower() == "raport.md"]
    if code != 0 or len(produced) != 1:
        restore()
        raise PipelineError(f"DataAnalyzer/main.py nie wygenerował raportu (kod {code}). "
                            f"Poprzedni raport (jeśli był) został zachowany.")
    tmp = ROOT / "Raport.md.tmp"
    produced[0].replace(tmp)
    tmp.replace(FINAL_REPORT)
    LOG.write(f">>> Raport zapisany: {FINAL_REPORT}")


# ----------------------------------------------------------------------------
# Podsumowanie i main
# ----------------------------------------------------------------------------
def print_summary(ok: bool, total_s: float) -> None:
    LOG.write()
    LOG.write("=" * 72)
    LOG.write("PODSUMOWANIE")
    LOG.write("=" * 72)
    for i, (name, status, secs) in enumerate(STEPS, start=1):
        LOG.write(f"{i:>2}. {name:<34} {status:<10} {secs:7.1f} s")
    LOG.write("-" * 72)
    if ok:
        LOG.write(f"WYNIK: SUKCES ({total_s:.0f} s)")
        LOG.write(f"Raport końcowy: {FINAL_REPORT}")
        LOG.write(f"Surowe czasy:   {CSV_CPP.relative_to(ROOT)}, {CSV_CS.relative_to(ROOT)}")
        LOG.write(f"Log / sprzęt:   {LOG_PATH.relative_to(ROOT)}, {ENV_PATH.relative_to(ROOT)}")
    else:
        LOG.write(f"WYNIK: BŁĄD, pipeline zatrzymany ({total_s:.0f} s). Raport nie został zaktualizowany.")


def pipeline(args: argparse.Namespace, workdir: Path) -> None:
    info: dict = {}
    with Step("Środowisko"):
        info = check_environment(args.reps)
        config = load_config()

    with Step("Walidacja danych (validate_data.py)"):
        step_validate()

    with Step("Kompilacja C++ (Release x64)"):
        main_exe, test_exe = build_cpp(info, workdir)
    cs_main, cs_tests = find_project_pair(CS_DIR, "*.csproj", "C#")

    if args.skip_tests:
        skipped("Testy C++")
        skipped("Testy C#")
        LOG.write("\nUWAGA: pominięto testy (--skip-tests). To nie jest pomiar oficjalny.")
    else:
        with Step("Testy C++"):
            run_cpp_tests(test_exe)
        with Step("Testy C#"):
            run_cs_tests(info, cs_tests)

    with Step("Kompilacja C# (Release)"):
        build_cs(info, cs_main)

    for path in (CSV_CPP, CSV_CS):          # stare wyniki nie moga udawac nowych
        try:
            path.unlink(missing_ok=True)
        except OSError as exc:
            raise PipelineError(f"Nie można usunąć starego pliku {path.name} ({exc}). Zamknij go w innym programie.")

    LOG.write("Pomiar: nie uruchamiaj w tym czasie innych ciężkich programów.")
    with Step("Pomiar: program C++"):
        code, _ = run([main_exe, DATA_DIR, args.reps, CSV_CPP], cwd=workdir)
        if code != 0:
            raise PipelineError(f"Program C++ zakończył się błędem (kod {code}).")
    with Step("Pomiar: program C#"):
        code, _ = run([info["_dotnet_path"], "run", "--project", cs_main, "-c", "Release", "--no-build",
                       "--", DATA_DIR, args.reps, CSV_CS], cwd=CS_DIR)
        if code != 0:
            raise PipelineError(f"Program C# zakończył się błędem (kod {code}).")

    with Step("Kontrola wyników (CSV vs Data/)"):
        LOG.write("Liczę oczekiwane wyniki niezależnie, wprost z plików danych...")
        expected = compute_expected(config)
        for path, lang in ((CSV_CPP, "cpp"), (CSV_CS, "cs")):
            rows, groups = check_csv(path, lang, args.reps, expected)
            LOG.write(f">>> {path.name}: {rows} wierszy, {groups} zestawów, wszystkie result_count zgodne")

    with Step("Analiza (DataAnalyzer) -> Raport.md"):
        step_analyze()


def main() -> int:
    try:
        sys.stdout.reconfigure(errors="replace")  # type: ignore[attr-defined]
    except (AttributeError, ValueError):
        pass

    parser = argparse.ArgumentParser(description="Pipeline: walidacja danych, testy, programy, analiza, Raport.md")
    parser.add_argument("--reps", type=int, default=DEFAULT_REPS,
                        help=f"liczba powtórzeń pomiaru na zestaw (domyślnie {DEFAULT_REPS})")
    parser.add_argument("--skip-tests", action="store_true",
                        help="pomiń testy (tylko do szybkich prób, nie do oficjalnego pomiaru)")
    args = parser.parse_args()
    if args.reps <= 0:
        parser.error("--reps musi być dodatnie")

    t0 = time.perf_counter()
    workdir = Path(tempfile.mkdtemp(prefix="lwp_bench_"))
    ok = False
    try:
        pipeline(args, workdir)
        ok = True
    except PipelineError as exc:
        LOG.write()
        LOG.write(f"[BŁĄD] {exc}")
    except KeyboardInterrupt:
        LOG.write("\n[PRZERWANO] Przerwano przez użytkownika.")
    except Exception:  # nieoczekiwany blad skryptu: pokaz pelny slad, ale zapisz log i podsumowanie
        LOG.write("\n[NIEOCZEKIWANY BŁĄD SKRYPTU]")
        LOG.write(traceback.format_exc())
    finally:
        shutil.rmtree(workdir, ignore_errors=True)
        print_summary(ok, time.perf_counter() - t0)
        LOG.save()
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
