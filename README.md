# NDT Moonshine Voice Assistant

An on-device voice assistant for NDT inspection workflows using
Moonshine Voice.

## Architecture

Microphone
    ↓
Moonshine ASR
    ↓
Speech-to-Text
    ↓
NDT Command Engine
    ↓
Inspection Manager
    ↓
Inspection Workflow
    ↓
Reports / Logs

## Supported NDT Methods

- UT - Ultrasonic Testing
- PAUT - Phased Array Ultrasonic Testing
- VT - Visual Testing
- RT - Radiographic Testing
- MT - Magnetic Particle Testing
- PT - Penetrant Testing
- ET - Eddy Current Testing

## Installation

Create virtual environment:

python -m venv .venv

Activate:

.venv\Scripts\Activate.ps1

Install dependencies:

pip install -r requirements.txt

## Run

python -m src.main

## Example Commands

Start ultrasonic inspection.

Start visual inspection.

Pause inspection.

Resume inspection.

Stop inspection.