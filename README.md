# CleanRoomX — Cleanroom HVAC & Electrical Design Toolkit

A Python engineering toolkit for preliminary cleanroom design calculations. It estimates supply airflow from room volume and air-change rate, checks pressure cascade targets, and produces a room/load schedule.

## Features
- Room-wise airflow sizing using ACH × room volume.
- Preliminary sensible-load summary from user-entered loads.
- Pressure-cascade target checks between adjacent rooms.
- CSV room schedule and JSON pressure-cascade output.

## Run on Windows
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```
Edit `data/rooms.json` before running. Outputs are written to `output/`.

## Tests
```powershell
python -m unittest discover -s tests
```

## Engineering boundary
This is a preliminary educational design aid, not a substitute for applicable ISO 14644/GMP requirements, detailed psychrometric analysis, fire/smoke design, equipment selection, or review by a qualified HVAC engineer. Confirm all criteria with project specifications and local codes.