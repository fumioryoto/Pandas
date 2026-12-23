@echo off
setlocal
cd /d "%~dp0"
set "PATH=%CD%\.venv\Scripts;%PATH%"
if not exist ".venv\Scripts\python.exe" goto setup
".venv\Scripts\python.exe" -c "import jupyterlab, pandas, matplotlib, duckdb, openpyxl, pyarrow" >nul 2>&1
if errorlevel 1 goto setup
goto launch
:setup
echo Preparing the Python environment. First setup needs internet access.
if not exist ".venv\Scripts\python.exe" py -3.14 -m venv .venv
if not exist ".venv\Scripts\python.exe" goto failed
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto failed
:launch
if not exist "data\large\sales_12003.csv" ".venv\Scripts\python.exe" tools\make_data.py --rows 12003
if errorlevel 1 goto failed
echo Keep this window open while learning. Save your work and press Ctrl+C here to stop.
".venv\Scripts\python.exe" -m jupyterlab --ServerApp.default_url=/lab/tree/START_HERE.ipynb --ServerApp.ip=127.0.0.1
if errorlevel 1 goto failed
exit /b 0
:failed
echo Please read README.md for setup help. The error is printed above.
pause
exit /b 1
