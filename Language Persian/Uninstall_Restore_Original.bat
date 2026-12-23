@echo off
title Northgard - Restore Original Game Files
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0data\patch_pak.ps1" -Mode uninstall -PackageRoot "%~dp0."
pause
