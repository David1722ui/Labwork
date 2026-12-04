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
echo    p seat                     - номер места
echo    p self.size                - сколько мест в зале
echo    p 0 ^<= seat ^<= self.size   - условие из кода (True для 0 - вот ошибка)
echo    p 1 ^<= seat ^<= self.size   - правильное условие
echo    c                          - продолжить (остановится ещё на 11 и -1)
echo ============================================================
echo.
cd before_fix
%PY% -m unittest test_solution.BookingTests.test_03_out_of_range
pause
