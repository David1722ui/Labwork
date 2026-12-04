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
echo  Отладка в pdb на версии с дефектом.
echo  Программа остановится на breakpoint() и покажет (Pdb).
echo  Вводите команды и нажимайте Enter:
echo.
echo    p score         - значение переменной score
echo    p score ^> 90    - условие из кода (False для 90 - вот ошибка)
echo    p score ^>= 90   - правильное условие
echo    n               - выполнить следующую строку
echo    c               - продолжить (тест остановится ещё на 75 и 50)
echo ============================================================
echo.
cd before_fix
%PY% -m unittest test_solution.GradeTests.test_02_lower_bounds
pause
