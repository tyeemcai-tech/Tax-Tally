@echo off
cd /d "%~dp0"
if "%LLM_MODEL%"=="" set "LLM_MODEL=qwen3.5:4b"
if "%EMBED_MODEL%"=="" set "EMBED_MODEL=qwen3-embedding:0.6b"

if not exist .venv\Scripts\python.exe python -m venv .venv || goto :fail
.venv\Scripts\python -m pip install --upgrade pip || goto :fail
.venv\Scripts\python -m pip install -r requirements.txt || goto :fail

where ollama >nul 2>nul
if errorlevel 1 goto :noollama
ollama pull %EMBED_MODEL% || goto :fail
ollama pull %LLM_MODEL% || goto :fail

if not exist data\raw mkdir data\raw
echo.
echo Setup finished. Put your PDFs in the data\raw folder.
pause
exit /b 0

:noollama
echo Ollama is not installed. Get it from https://ollama.com/download
echo Then open a new terminal and run setup.bat again.
pause
exit /b 1

:fail
echo Setup failed. See the error messages above.
pause
exit /b 1