@echo off
title Push Tieng Trung Xuong len GitHub
cd /d "%~dp0"
echo ========================================================
echo   DANG DAY TOAN BO CODE LEN GITHUB (NHANH MAIN)
echo ========================================================
echo.
git push -u origin main
echo.
echo ========================================================
if %ERRORLEVEL% EQU 0 (
    echo [THANH CONG] Da day toan bo ma nguon len GitHub hoan tat!
) else (
    echo [CHU Y] Neu trinh duyet bat len hop thoai GitHub, hay bam Dang nhap (Sign in).
)
echo ========================================================
pause
