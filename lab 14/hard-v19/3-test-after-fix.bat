@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PYTHONUTF8=1
set PY=
where py >nul 2>nul && set PY=py
if not defined PY (
  where python >nul 2>nul && set PY=python
)
if not defined PY (
  echo.
  echo  Python не найден.
  echo  Скачайте его с https://www.python.org/downloads/ и при установке
  echo  отметьте галочку "Add python.exe to PATH". Потом запустите этот файл снова.
  echo.
  pause
  exit /b
)
echo ============================================================
echo  Тесты на ИСПРАВЛЕННОЙ версии (solution.py). Ожидается OK.
echo ============================================================
echo.
set PYTHONBREAKPOINT=0
%PY% -m unittest -v
pause
