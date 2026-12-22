@echo off
rem Records the assistant scenes of the demo video. A Chrome window opens: paste your Otari key
rem in AI model settings and press "Save and start". Then do not touch the window until it closes.
cd /d "%~dp0"
py record_llm.py
echo.
echo Done. Tell the operator: hazirdir.
pause
