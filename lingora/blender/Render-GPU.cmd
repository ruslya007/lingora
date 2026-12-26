@echo off
cd /d "%~dp0"
set "BLENDER="
for /f "delims=" %%D in ('where blender.exe 2^>nul') do set "BLENDER=%%D"
for /d %%D in ("%ProgramFiles%\Blender Foundation\Blender *") do if exist "%%~fD\blender.exe" set "BLENDER=%%~fD\blender.exe"
if not "%~1"=="" set "BLENDER=%~1"
if not defined BLENDER (
 echo Pretahnete blender.exe na tento soubor.
 pause
 exit /b 1
)
echo Rendering 16 images via OptiX or CUDA...
"%BLENDER%" -b --python-exit-code 1 -P cards.py -- --blend >Render-GPU.log 2>&1
if errorlevel 1 (
 type Render-GPU.log
 pause
 exit /b 1
)
echo Hotovo. Vysledky ve slozce gpu.
pause
