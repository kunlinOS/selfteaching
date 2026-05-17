@echo off
cd /d "%~dp0"
if not exist ".jupyter-runtime" mkdir ".jupyter-runtime"
set JUPYTER_RUNTIME_DIR=%CD%\.jupyter-runtime
".venv\Scripts\python.exe" -m jupyter lab
