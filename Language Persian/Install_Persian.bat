@echo off
title Northgard Persian Localization Installer
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0data\patch_pak.ps1" -Mode install -PackageRoot "%~dp0."
pause
