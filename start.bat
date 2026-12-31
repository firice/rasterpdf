@echo off
cd /d "%~dp0"
if not exist "%~dp0start.py" (
  echo 无法进入工具目录：%~dp0
  pause
  exit /b 1
)
py -3 --version >nul 2>nul
if not errorlevel 1 (
  py -3 "%~dp0start.py"
  set "EXIT_CODE=%errorlevel%"
  goto :finish
)
python --version >nul 2>nul
if not errorlevel 1 (
  python "%~dp0start.py"
  set "EXIT_CODE=%errorlevel%"
  goto :finish
)
echo 找不到 Python 3。请安装 Python 3.7 或更高版本后重试。
set "EXIT_CODE=1"
:finish
if not "%EXIT_CODE%"=="0" pause
exit /b %EXIT_CODE%
