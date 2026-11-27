@echo off
title DevTrace AI — Autonomous Debugger
echo =======================================================
echo       Starting DevTrace AI Autonomous Dashboard
echo =======================================================
cd /d "%~dp0"
if exist .venv\Scripts\activate.bat (
    call .venv\Scripts\activate.bat
)
python -m streamlit run ui/app.py
pause
