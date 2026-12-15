@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
set "WYNIK=1"

echo ============================================================
echo   BENCHMARK - Liczby w przedziale (C++ / C#)
echo ============================================================
echo.

rem --- Krok 1: szukamy Pythona ---------------------------------
set "PY="
py -3 --version >nul 2>&1 && set "PY=py -3"
if not defined PY (
    python --version >nul 2>&1 && set "PY=python"
)
if not defined PY (
    echo [BLAD] Nie znaleziono Pythona.
    echo.
    echo Zainstaluj go ze strony https://www.python.org/downloads/
    echo W instalatorze ZAZNACZ pole "Add python.exe to PATH".
    echo Potem zamknij to okno i kliknij ten plik jeszcze raz.
    goto :koniec
)
echo [1/4] Python znaleziony: %PY%

rem --- Krok 2: srodowisko wirtualne (tylko za pierwszym razem) --
if not exist ".venv\Scripts\python.exe" (
    echo [2/4] Tworze srodowisko wirtualne .venv - to trwa chwile, tylko raz...
    %PY% -m venv .venv
    if errorlevel 1 (
        echo [BLAD] Nie udalo sie utworzyc srodowiska wirtualnego.
        goto :koniec
    )
) else (
    echo [2/4] Srodowisko wirtualne .venv juz istnieje.
)

rem --- Krok 3: biblioteki z requirements.txt --------------------
echo [3/4] Instaluje biblioteki z requirements.txt...
".venv\Scripts\python.exe" -m pip install -r requirements.txt --disable-pip-version-check -q
if errorlevel 1 (
    echo [BLAD] Instalacja bibliotek nie powiodla sie. Sprawdz polaczenie z internetem.
    goto :koniec
)

rem --- Krok 4: benchmark ----------------------------------------
echo [4/4] Uruchamiam benchmark. NIE RUSZAJ komputera do konca pomiarow.
echo.
".venv\Scripts\python.exe" benchmark.py %*
set "WYNIK=%errorlevel%"

echo.
if "%WYNIK%"=="0" (
    echo ============================================================
    echo   GOTOWE. Raport koncowy: Raport.md w tym folderze.
    echo ============================================================
) else (
    echo ============================================================
    echo   BLAD. Przeczytaj linie z napisem [BLAD] wyzej.
    echo   Pelny log: Results\benchmark_run.log
    echo   Pomoc: instrukcja.md, rozdzial "Co zrobic, gdy wyskoczy blad".
    echo ============================================================
)

:koniec
echo.
pause
exit /b %WYNIK%
